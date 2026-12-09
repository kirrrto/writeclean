#!/usr/bin/env python3
"""Advisory local text-diff audit. No network or writes."""
import argparse
import collections
import json
import re
from pathlib import Path

PATTERNS = {
    "numbers": r"(?<![0-9.])[-+−≤≥<>≈]?\s*\d+(?:[.,]\d+)*(?:\s*(?:万元|美元|分钟|小时|GiB|mAh|GB|MB|ms|kg|mm|°C|℃|%|元|天|次|年|月|日|W|万|亿))?",
    "urls": r"https?://[^\s<>\"）)。]+",
    "quotes": r"“[^”\n]+”|「[^」\n]+」|『[^』\n]+』",
    "fenced_code": r"```[^\n]*\n[\s\S]*?```",
    "inline_code": r"`[^`\n]+`",
}
SIGNALS = {
    "formulaic_contrast": r"不是.{1,50}[，,]而是",
    "generic_opening": r"在(?:当今|如今|数字化浪潮|快速发展)的?",
    "inflation": r"前所未有|革命性|颠覆性|赋能|全方位",
    "generic_closing": r"综上所述|总而言之|毋庸置疑",
}

def audit(before, after):
    result = {}
    for key, pattern in PATTERNS.items():
        def counts(text):
            return collections.Counter(re.sub(r"\s+", "", s) if key == "numbers" else s for s in re.findall(pattern, text))
        a, b = counts(before), counts(after)
        result[key] = {"removed": dict(a-b), "added": dict(b-a)}
    result["signals"] = {key: len(re.findall(pattern, after)) for key, pattern in SIGNALS.items()}
    result["notice"] = "Advisory only. Review changes in context; no authorship or quality score."
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revised", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.original.read_text(encoding="utf-8"), args.revised.read_text(encoding="utf-8")), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
