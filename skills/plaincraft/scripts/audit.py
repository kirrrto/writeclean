#!/usr/bin/env python3
"""Advisory local text-diff audit. No network or writes."""
import argparse
import collections
import json
import re
from pathlib import Path

# Match longer units first; do not absorb an unrelated word's prefix.
UNITS = sorted("万元 美元 分钟 小时 毫秒 秒 GiB MiB TiB mAh Ah kWh Wh kW MW GB MB TB KB Hz kHz MHz GHz MPa kPa Pa AW mW W kV mV V mA A kg mg g km cm mm μm mL ml L °C °F ℃ ℉ % ‰ 元 天 次 年 月 日 万 亿 倍 GB/s MB/s km/h m/s rpm dB".split(), key=len, reverse=True)
UNIT = "|".join(map(re.escape, UNITS))
PATTERNS = {
    "numbers": rf"(?<![0-9.])(?:<=|>=|[-+−≤≥<>≈])?[ \t]*\d+(?:[.,]\d+)*(?:[ \t]*(?:{UNIT}))(?![A-Za-z])|(?<![0-9.])(?:<=|>=|[-+−≤≥<>≈])?[ \t]*\d+(?:[.,]\d+)*",
    "urls": r"https?://[^\s<>\"“”‘’\x60，。；！？、）】》]+",
    "quotes": r'“[^”\n]+”|「[^」\n]+」|『[^』\n]+』|"[^"\n]+"|‘[^’\n]+’',
    "inline_code": r"(?<!`)(`+)(?!`)([^\n]+?)(?<!`)\1(?!`)",
}
SIGNALS = {
    "formulaic_contrast": r"不是.{1,50}[，,]而是",
    "generic_opening": r"在(?:当今|如今|数字化浪潮|快速发展)的?",
    "inflation": r"前所未有|革命性|颠覆性|赋能|全方位",
    "generic_closing": r"综上所述|总而言之|毋庸置疑",
}
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})[^\n]*$", re.M)

def fences(text):
    """Return exact fenced blocks and mask them for prose-only checks."""
    blocks, chunks, pos = [], [], 0
    while (start := FENCE.search(text, pos)):
        mark = start.group(1)
        end_re = re.compile(r"^ {0,3}" + re.escape(mark[0]) + r"{" + str(len(mark)) + r",}[ \t]*$", re.M)
        end = end_re.search(text, start.end())
        stop = end.end() if end else len(text)
        chunks.append(text[pos:start.start()])
        blocks.append(text[start.start():stop])
        pos = stop
    chunks.append(text[pos:])
    return blocks, "\n".join(chunks)

def trim_url(s):
    # Treat unmatched closing parentheses as prose punctuation, but preserve
    # balanced parentheses in paths. Terminal punctuation remains ambiguous.
    s = s.rstrip(".,;!")
    while s.endswith(")") and s.count(")") > s.count("("):
        s = s[:-1]
    return s

def extract(text):
    blocks, prose = fences(text)
    result = {"fenced_code": collections.Counter(blocks)}
    result["inline_code"] = collections.Counter(m.group(0) for m in re.finditer(PATTERNS["inline_code"], prose))
    prose = re.sub(PATTERNS["inline_code"], " ", prose)
    result["urls"] = collections.Counter(trim_url(m.group(0)) for m in re.finditer(PATTERNS["urls"], prose))
    prose = re.sub(PATTERNS["urls"], " ", prose)
    result["quotes"] = collections.Counter(m.group(0) for m in re.finditer(PATTERNS["quotes"], prose))
    result["numbers"] = collections.Counter(re.sub(r"[ \t]+", "", m.group(0)) for m in re.finditer(PATTERNS["numbers"], prose))
    return result, prose

def audit(before, after):
    a, _ = extract(before)
    b, prose = extract(after)
    result = {key: {"removed": dict(a[key]-b[key]), "added": dict(b[key]-a[key])} for key in a}
    result["signals"] = {key: len(re.findall(pattern, prose)) for key, pattern in SIGNALS.items()}
    result["notice"] = ("Advisory only. Review changes in context; no authorship or quality score. "
                        "Matching counts cannot verify entity/value relationships, negation, dates, claims, or intent. "
                        "URL punctuation and uncommon units may require manual review.")
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revised", type=Path)
    args = parser.parse_args()
    try:
        result = audit(args.original.read_text(encoding="utf-8-sig"), args.revised.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
