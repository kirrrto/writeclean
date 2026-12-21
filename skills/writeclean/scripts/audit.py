#!/usr/bin/env python3
"""Advisory local text-diff audit. No network or writes."""
import argparse
import collections
import json
import re
from pathlib import Path

# Match longer units first; do not absorb an unrelated word's prefix.
UNITS = sorted(
    set(
        "万元 美元 分钟 小时 毫秒 秒 GiB MiB TiB mAh Ah kWh Wh kW MW GB MB TB KB "
        "Hz kHz MHz GHz MPa kPa Pa AW mW W kV mV V mA A kg mg g km cm mm μm µm mL ml L "
        "°C °F ℃ ℉ % ‰ 元 天 次 年 月 日 万 亿 倍 GB/s MB/s km/h m/s rpm dB "
        "Gbps Mbps kbps bps ms μs µs us ns sec seconds second min minutes minute "
        "hrs hr hours hour days day weeks week months month years year times "
        "thousand million billion trillion percent ppm ppb "
        "个百分点 百分点 pp 台 件 套 块 盏 份 封 单 "
        "USD CNY RMB EUR GBP JPY h s m K M B k".split()
    )
    | {"percentage points", "percentage point"},
    key=lambda s: (-len(s), s),
)
UNIT = "|".join(r"[ \t]+".join(map(re.escape, u.split(" "))) for u in UNITS)
ISO_DATE = r"(?<![0-9.])\d{4}[-/]\d{1,2}[-/]\d{1,2}(?![0-9])"
CURR = r"(?:US\$|HK\$|NT\$|CA\$|AU\$|[\$¥￥€£]|(?<![A-Za-z])(?:USD|CNY|RMB|EUR|GBP|JPY))[ \t]*"
NUM_CORE = r"\d+(?:[.,]\d+)*(?:[eE][+-]?\d+)?"
NUM_UNIT = rf"{NUM_CORE}(?:[ \t]*(?:{UNIT})(?![A-Za-z]))?"
PATTERNS = {
    "numbers": (
        rf"{ISO_DATE}"
        rf"|(?<![-=])(?:<=|>=|!=|[≤≥<>≈≠±~])[ \t]*(?:[-+−])?(?:{CURR})?{NUM_UNIT}"
        rf"|(?<![0-9A-Za-z.%‰°℃℉\$¥￥€£μµ])[-+−](?:{CURR})?{NUM_UNIT}"
        rf"|{CURR}{NUM_UNIT}"
        rf"|(?<![0-9.]){NUM_UNIT}"
    ),
    "urls": r"https?://[^\s<>\"“”‘’\x60，。；！？、（）【】《》「」『』]+",
    "quotes": r'“[^”\n]+”|「[^」\n]+」|『[^』\n]+』|"[^"\n]+"|‘(?:[^’\n]|(?<=[A-Za-z])’(?=[A-Za-z]))+’',
    "inline_code": r"(?<!`)(`+)(?!`)([^\n]+?)(?<!`)\1(?!`)",
}
SIGNALS = {
    "editorial_marker": (
        r"\[[ \t]*(?:待核|待填|编注|编辑注|编辑备注|TBD|TODO|editor(?:['’]s)?(?: note)?)"
        r"[ \t]*(?:[:：][^\]\r\n]*)?\]"
        r"|【[ \t]*(?:待核|待填|编注|编辑注|编辑备注|TBD|TODO)[ \t]*(?:[:：][^】\r\n]*)?】"
        r"|(?m:^[ \t]*(?:编辑备注|编辑提示|编制提示|讲稿提示|口播提示|speaker notes?|editor['’]s note)[ \t]*[:：])"
        r"|<!--"
    ),
    "formulaic_contrast": (
        r"不是.{1,50}[，,]而是"
        r"|\b(?:it(?:'s|’s| is)|this is|that(?:'s|’s| is))\s+not\s+(?:just\s+|merely\s+)?[^.!?\n]{1,50}[,;—–-]\s*(?:it(?:'s|’s| is)|this is|that(?:'s|’s| is))\b"
    ),
    "generic_opening": (
        r"在(?:当今|如今|数字化浪潮|快速发展)的?"
        r"|\bin today(?:'s|’s)\s+(?:fast-paced|rapidly\s+evolving|digital|modern)\b"
    ),
    "inflation": (
        r"前所未有|革命性|颠覆性|赋能|全方位"
        r"|\b(?:groundbreaking|game-?changing|revolutionary|transformative|unprecedented|bold new era)\b"
    ),
    "generic_closing": (
        r"综上所述|总而言之|毋庸置疑"
        r"|\b(?:in conclusion|to sum up|needless to say|all in all)\b"
    ),
}
FENCE = re.compile(r"^ {0,3}(?:(`{3,})[^`\n]*|(~{3,})[^\n]*)$", re.M)

def fences(text):
    """Return exact fenced blocks and mask them for prose-only checks."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    blocks, chunks, pos = [], [], 0
    while (start := FENCE.search(text, pos)):
        mark = start.group(1) or start.group(2)
        end_re = re.compile(r"^ {0,3}" + re.escape(mark[0]) + r"{" + str(len(mark)) + r",}[ \t]*$", re.M)
        end = end_re.search(text, start.end())
        stop = end.end() if end else len(text)
        chunks.append(text[pos:start.start()])
        blocks.append(text[start.start():stop])
        pos = stop
    chunks.append(text[pos:])
    return blocks, "\n".join(chunks)

def trim_url(s):
    # Treat trailing prose punctuation and unmatched closing brackets as
    # outside the URL, while preserving balanced parentheses/brackets.
    while True:
        prev = s
        s = s.rstrip(".,;:!?")
        while s.endswith(")") and s.count(")") > s.count("("):
            s = s[:-1]
        while s.endswith("]") and s.count("]") > s.count("["):
            s = s[:-1]
        if s == prev:
            return s

def _mask_spans(text, spans):
    if not spans:
        return text
    parts, pos = [], 0
    for start, end in spans:
        parts.append(text[pos:start])
        parts.append(" " * (end - start))
        pos = end
    parts.append(text[pos:])
    return "".join(parts)

def _extract_numbers(prose):
    counts = collections.Counter()
    prev_end = None
    for m in re.finditer(PATTERNS["numbers"], prose):
        token = re.sub(r"[ \t]+", "", m.group(0))
        if prev_end is not None and token[0] in "-+−":
            gap = prose[prev_end:m.start()]
            if not gap:
                token = token[1:]
            elif (
                token[0] in "-−"
                and 1 <= len(gap) <= 4
                and re.fullmatch(r"[\u4e00-\u9fff]+", gap)
                and prose.startswith(gap, m.end())
            ):
                token = token[1:]
        counts[token] += 1
        prev_end = m.end()
    return counts

def extract(text):
    blocks, prose = fences(text)
    result = {"fenced_code": collections.Counter(blocks)}
    code_matches = list(re.finditer(PATTERNS["inline_code"], prose))
    result["inline_code"] = collections.Counter(m.group(0) for m in code_matches)
    no_code = _mask_spans(prose, [m.span() for m in code_matches])
    url_spans = []
    url_counts = collections.Counter()
    for m in re.finditer(PATTERNS["urls"], no_code):
        trimmed = trim_url(m.group(0))
        url_counts[trimmed] += 1
        url_spans.append((m.start(), m.start() + len(trimmed)))
    result["urls"] = url_counts
    quote_spans = [m.span() for m in re.finditer(PATTERNS["quotes"], no_code)]
    result["quotes"] = collections.Counter(prose[start:end] for start, end in quote_spans)
    no_code_or_urls = _mask_spans(no_code, url_spans)
    result["numbers"] = _extract_numbers(no_code_or_urls)
    signal_prose = _mask_spans(no_code_or_urls, quote_spans)
    return result, signal_prose

def audit(before, after):
    a, _ = extract(before)
    b, signal_prose = extract(after)
    result = {key: {"removed": dict(a[key]-b[key]), "added": dict(b[key]-a[key])} for key in a}
    result["signals"] = {key: len(re.findall(pattern, signal_prose, re.I)) for key, pattern in SIGNALS.items()}
    result["notice"] = ("Advisory only. Review changes in context; no authorship or quality score. "
                        "Matching counts cannot verify entity/value relationships, negation, claims, or intent. "
                        "URL punctuation, non-ISO dates, and uncommon units may require manual review.")
    return result

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revised", type=Path)
    args = parser.parse_args(argv)
    try:
        result = audit(args.original.read_text(encoding="utf-8-sig"), args.revised.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
