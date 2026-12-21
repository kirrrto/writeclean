#!/usr/bin/env python3
"""Find common review residue and missing slide comparisons in local PPTX/DOCX files."""
import argparse
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import unquote
import xml.etree.ElementTree as ET
from zipfile import BadZipFile, ZipFile
import zlib

# Do not create a bytecode cache in the installed skill when running the CLI.
if __name__ == "__main__":
    sys.dont_write_bytecode = True
import audit

MAX_ENTRIES = 12000
MAX_XML = 16 * 1024 * 1024
MAX_TOTAL = 96 * 1024 * 1024
FALSE = {"0", "false", "off", "no"}
REVISION = {"ins", "del", "moveFrom", "moveTo", "cellIns", "cellDel", "cellMerge",
            "moveFromRangeStart", "moveToRangeStart", "numberingChange", "tblGridChange"}


def local(name):
    return name.rsplit("}", 1)[-1]


def normalized(value):
    return "".join(value.casefold().split())


def markers(text):
    _, prose = audit.extract(text)
    return sum(1 for _ in re.finditer(audit.SIGNALS["editorial_marker"], prose, re.I))


class Parts:
    """Read selected XML in memory. Ignore binaries, macros and external references."""

    def __init__(self, archive):
        self.archive = archive
        names = archive.namelist()
        if len(names) > MAX_ENTRIES or len(names) != len(set(names)):
            raise ValueError
        self.names = set(names)
        self.remaining = MAX_TOTAL

    def xml(self, name):
        size = self.archive.getinfo(name).file_size
        if size > min(MAX_XML, self.remaining):
            raise ValueError
        self.remaining -= size
        data = self.archive.read(name)
        # Ordinary OOXML is UTF-8. Reject alternate encodings with NULs and DTDs.
        if b"\0" in data or re.search(br"<!\s*(DOCTYPE|ENTITY)", data, re.I):
            raise ValueError
        root = ET.fromstring(data)
        # Use local tags to support both strict and transitional OOXML namespaces.
        for node in root.iter():
            node.tag = local(node.tag)
        return root


def slide_order(parts):
    presentation = parts.xml("ppt/presentation.xml")
    rels = parts.xml("ppt/_rels/presentation.xml.rels")
    targets = {}
    for rel in rels.findall("Relationship"):
        if not rel.get("Type", "").endswith("/slide"):
            continue
        if rel.get("TargetMode", "Internal").lower() != "internal":
            continue
        target = posixpath.normpath(posixpath.join("ppt", unquote(rel.attrib["Target"]))).lstrip("/")
        if not target.startswith("ppt/") or rel.attrib["Id"] in targets:
            raise ValueError
        targets[rel.attrib["Id"]] = target
    result = []
    for item in presentation.findall("sldIdLst/sldId"):
        rel_id = next((v for k, v in item.attrib.items() if k.endswith("}id")), None)
        result.append(targets[rel_id])
    if presentation.tag != "presentation" or not result or len(result) != len(set(result)):
        raise ValueError
    return result


def is_hidden(shape):
    props = shape.find("./*/cNvPr")
    return props is not None and props.get("hidden", "0").lower() not in FALSE


def para_text(node):
    return "".join(t.text or "" for t in node.iter("t"))


def slide_text(tree):
    """Collect visible text by paragraph. In a table also check within each cell."""
    hidden, paragraphs, cells = 0, [], []
    stack = [tree]
    while stack:
        node = stack.pop()
        if node.tag in {"sp", "grpSp", "graphicFrame", "cxnSp", "pic", "contentPart"}:
            if is_hidden(node):
                hidden += 1
                continue
        if node.tag == "p":
            paragraphs.append(para_text(node))
        elif node.tag == "tc":
            lines = [para_text(p) for p in node.iter("p")]
            paragraphs.extend(lines)
            cells.append("\n".join(lines))
        else:
            stack.extend(reversed(list(node)))
    return hidden, paragraphs, cells


def check_slides(parts, required, add):
    order = slide_order(parts)
    if any(page < 1 or page > len(order) or not normalized(term) for page, term in required):
        raise ValueError
    for number, name in enumerate(order, 1):
        root = parts.xml(name)
        tree = root.find("cSld/spTree")
        if root.tag != "sld" or tree is None:
            raise ValueError
        location = f"slide {number}"
        hidden = root.get("show", "1").lower() in FALSE
        add("hidden_slide", location, int(hidden))
        count, paras, cells = slide_text(tree)
        add("hidden_shape", location, count)
        add("editorial_marker", location, sum(markers(p) for p in paras))
        visible = [] if hidden else [normalized(s) for s in paras + cells]
        for index, (page, term) in enumerate(required, 1):
            if page == number and not any(normalized(term) in s for s in visible):
                add("missing_required", location, 1, requirement=index)
    for name in sorted(parts.names):
        if not re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", name, re.I):
            continue
        notes = parts.xml(name)
        count = 0
        for shape in notes.iter("sp"):
            ph = shape.find("nvSpPr/nvPr/ph")
            if ph is not None and ph.get("type") in {"dt", "sldImg", "sldNum", "hdr", "ftr"}:
                continue
            count += sum(bool(para_text(p).strip()) for p in shape.iter("p"))
        add("speaker_notes", name, count)
    return len(order)


def check_word(parts, add):
    if "word/document.xml" not in parts.names:
        raise ValueError
    for name in sorted(parts.names):
        if not re.fullmatch(r"word/(?:document|header\d*|footer\d*|footnotes|endnotes)\.xml", name):
            continue
        root = parts.xml(name)
        if name == "word/document.xml" and (root.tag != "document" or root.find("body") is None):
            raise ValueError
        add("tracked_revision", name,
            sum(n.tag in REVISION or n.tag.endswith("PrChange") for n in root.iter()))
        for index, p in enumerate(root.iter("p"), 1):
            # Nested text boxes have their own paragraphs. Count each run once.
            text, invisible, stack = [], 0, [p]
            while stack:
                node = stack.pop()
                if node.tag == "r":
                    value = "".join(t.text or "" for t in node.findall("t"))
                    text.append(value)
                    for opt in node.findall("rPr/*"):
                        if opt.tag in {"vanish", "webHidden", "specVanish"} and value.strip():
                            flag = next((v for k, v in opt.attrib.items() if local(k) == "val"), "1")
                            if flag.lower() not in FALSE:
                                invisible += 1
                                break
                else:
                    stack.extend(child for child in reversed(list(node)) if child.tag != "p")
            location = f"{name} paragraph {index}"
            add("hidden_text", location, invisible)
            add("editorial_marker", location, markers("".join(text)))


def inspect(path, required=()):
    kind = path.suffix.lower().lstrip(".")
    if kind not in {"pptx", "docx"} or (required and kind != "pptx"):
        raise ValueError
    findings = []

    def add(kind, location, count, **extra):
        if count:
            findings.append(dict(kind=kind, location=location, count=count, **extra))

    report = {"format": kind, "findings": findings}
    with ZipFile(path) as archive:
        parts = Parts(archive)
        if kind == "pptx":
            report["slides"] = check_slides(parts, required, add)
            report["requirements"] = len(required)
            pattern = r"ppt/(?:comments|threadedComments)/(?:modern|threaded)?comments?\d*\.xml"
        else:
            check_word(parts, add)
            pattern = r"word/comments\d*\.xml"
        for name in sorted(parts.names):
            if re.fullmatch(pattern, name, re.I):
                comments = parts.xml(name)
                count = sum(n.tag in {"cm", "comment", "threadedComment", "reply"}
                            for n in comments.iter())
                add("comments" if count else "comment_part", name, count or 1)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--require-on", nargs=2, action="append", default=[], metavar=("SLIDE", "TEXT"),
                        help="require visible text on this 1-based slide number (repeatable)")
    parser.add_argument("--strict", action="store_true", help="exit 1 when there are findings")
    args = parser.parse_args(argv)
    try:
        required = [(int(page), name) for page, name in args.require_on]
        report = inspect(args.file, required)
    except (OSError, BadZipFile, RuntimeError, LookupError, ValueError, ET.ParseError,
            EOFError, zlib.error, OverflowError):
        print("Cannot inspect input. Check the OOXML file, size limits and slide numbers.", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(args.strict and bool(report["findings"]))


if __name__ == "__main__":
    sys.exit(main())
