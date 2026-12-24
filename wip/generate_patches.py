#!/usr/bin/env python3
"""Write the text of a part's chapter drafts (wip/<part>/*.md) into chapter
documents in wip/<part>/patches/, laid out in the house style of the finished
chapters, with a placeholder pad for every patch still to be built.

A draft is a chapter when its first line reads "# Chapter NN — Title". Then:
"## Intro" or "## <Section>" headings, "### <Subheading>", paragraphs,
"**Patch:** <description>", "## Other Resources" with "- [title](url)" lines,
and "## Notes" (or "**Notes**"), after which nothing is read.

With --into-help the documents go straight into the part's folder in help/,
found by the chapters already there. An existing document keeps its Id; one
that already holds nodes or links is skipped unless --force is given.

Run:  python3 generate_patches.py [--part part-v] [--into-help] [--force] [chapter numbers...]
"""

import argparse
import os
import re
import sys
import uuid
from pathlib import Path

WIP = Path(__file__).resolve().parent
REPO = WIP.parent

LANG_VERSION = "2026.8.0"

COL_X = 72
COL_STEP = 480
TOP_Y = 196
BODY_W = 400
LINE_UNITS = 29650
LINE_HEIGHT = 18.4

GLYPH_UNITS = {
    **dict(zip(" abcdefghijklmnopqrstuvwxyz", [
        278, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833,
        556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500])),
    **dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", [
        667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722,
        778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611])),
    **dict.fromkeys(".,:;!/", 278),
    **dict.fromkeys("-()", 333),
    '"': 355, "'": 191,
}
GAP = 40

HEADER = re.compile(r"^# Chapter (\d+)\s*[—–-]\s*(.+?)\s*$")
PROLOGUE = re.compile(r"^\*\*(Role|Status)\b")
NOTES = re.compile(r"^(## Notes\b|\*\*Notes\b)", re.I)
RESOURCES = re.compile(r"^(Other|More) Resources$", re.I)
RESOURCE = re.compile(r"^[-*]\s+\[(.+?)\]\((\S+?)\)$")
PATCH = re.compile(r"^\*\*Patch:?\*\*:?\s*")
LIST_ITEM = re.compile(r"^([-*]|\d+\.)\s+")
INLINE_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
UNSUPPORTED = re.compile(r"^(```|>|\|)")

ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def new_id() -> str:
    n = uuid.uuid4().int
    chars = []
    for _ in range(22):
        n, r = divmod(n, 62)
        chars.append(ALPHABET[r])
    return "".join(reversed(chars))


def esc(text: str) -> str:
    text = (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )
    return text.replace("\n", "&#xD;&#xA;")


def units(text: str) -> int:
    return sum(GLYPH_UNITS.get(c, 556) for c in text)


def wrapped_lines(para: str) -> int:
    lines, width = 1, 0
    for word in para.split():
        w = units(word)
        if width and width + GLYPH_UNITS[" "] + w > LINE_UNITS:
            lines, width = lines + 1, w
        else:
            width += (GLYPH_UNITS[" "] if width else 0) + w
    return lines


def body_height(text: str) -> int:
    lines = sum(wrapped_lines(para) for para in text.split("\n"))
    return round(lines * LINE_HEIGHT) + 8


def pad(x, y, w, h, text, font, stringtype="Comment", showvalue=False):
    sv = '\n              <p:showvalue p:Type="Boolean">true</p:showvalue>' if showvalue else ""
    return f"""          <Pad Id="{new_id()}" Bounds="{x},{y},{w},{h}" ShowValueBox="true" isIOBox="true" Value="{esc(text)}">
            <p:TypeAnnotation LastCategoryFullName="Primitive" LastDependency="VL.CoreLib.vl">
              <Choice Kind="TypeFlag" Name="String" />
            </p:TypeAnnotation>
            <p:ValueBoxSettings>
              <p:fontsize p:Type="Int32">{font}</p:fontsize>{sv}
              <p:stringtype p:Assembly="VL.Core" p:Type="VL.Core.StringType">{stringtype}</p:stringtype>
            </p:ValueBoxSettings>
          </Pad>"""


def overlay(x, y, w, h):
    return f"""          <Overlay Id="{new_id()}" Bounds="{x},{y},{w},{h}">
            <p:ColorIndex p:Type="Int32">10</p:ColorIndex>
          </Overlay>"""


def top_strip(title: str):
    return [
        pad(72, 113, max(315, round(len(title) * 17.2)), 46, title, 22),
        pad(72, 86, 325, 25, "VL.TheBigBang", 12, showvalue=True),
        pad(552, 86, 66, 15, "Made by chk", 7),
        pad(617, 86, 140, 19, "https://www.3e8.studio", 7, "Link"),
        pad(792, 86, 369, 15,
            "If you find this material helpful, please consider supporting its development via", 7),
        pad(1160, 86, 140, 19, "https://www.ko-fi.com/chk", 7, "Link"),
    ]


def document(doc_id: str, pads: list, outdir: Path) -> str:
    def up(target):
        return Path(os.path.relpath(REPO / target, outdir)).as_posix()

    create_id, update_id = new_id(), new_id()
    pads_xml = "\n".join(pads)
    return f"""\ufeff<?xml version="1.0" encoding="utf-8"?>
<Document xmlns:p="property" xmlns:r="reflection" Id="{doc_id}" LanguageVersion="{LANG_VERSION}" Version="0.128">
  <NugetDependency Id="{new_id()}" Location="VL.CoreLib" />
  <Patch Id="{new_id()}">
    <Canvas Id="{new_id()}" DefaultCategory="Main" BordersChecked="false" CanvasType="FullCategory" />
    <Node Name="Application" Bounds="100,100" Id="{new_id()}">
      <p:NodeReference>
        <Choice Kind="ContainerDefinition" Name="Process" />
        <CategoryReference Kind="Category" Name="Primitive" />
      </p:NodeReference>
      <Patch Id="{new_id()}">
        <Canvas Id="{new_id()}" CanvasType="Group">
{pads_xml}
        </Canvas>
        <Patch Id="{create_id}" Name="Create" />
        <Patch Id="{update_id}" Name="Update" />
        <ProcessDefinition Id="{new_id()}">
          <Fragment Id="{new_id()}" Patch="{create_id}" Enabled="true" />
          <Fragment Id="{new_id()}" Patch="{update_id}" Enabled="true" />
        </ProcessDefinition>
      </Patch>
    </Node>
  </Patch>
  <NugetDependency Id="{new_id()}" Location="VL.Stride" />
  <NugetDependency Id="{new_id()}" Location="VL.Skia" />
  <DocumentDependency Id="{new_id()}" Location="{up("include/Nodes.vl")}" />
  <DocumentDependency Id="{new_id()}" Location="{up("VL.TheBigBang.vl")}" />
  <NugetDependency Id="{new_id()}" Location="VL.Stride.TextureFX" />
</Document>
"""


def clean(text: str) -> str:
    text = INLINE_LINK.sub(r"\1 (\2)", text)
    text = text.replace("`", "").replace("**", "").replace("__", "")
    return text.replace(" — ", " - ").replace("—", " - ").strip()


def join_lines(lines):
    out = []
    for line in lines:
        if out and not LIST_ITEM.match(line):
            out[-1] += " " + line
        else:
            out.append(line)
    return "\n".join(out)


def parse_draft(path: Path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    head = HEADER.match(lines[0]) if lines else None
    if not head:
        return None, []
    chapter = {"num": int(head.group(1)), "title": head.group(2),
               "sections": [], "resources": None}
    warnings = []
    section = None
    in_prologue = False
    buf = []

    def flush():
        if buf and section is not None:
            text = join_lines(buf)
            if PATCH.match(text):
                section["paras"].append(("patch", PATCH.sub("", text, count=1)))
            else:
                section["paras"].append(("text", text))
        buf.clear()

    for n, line in enumerate(lines[1:], start=2):
        stripped = line.strip()
        if NOTES.match(stripped):
            break
        if line.startswith("## "):
            flush()
            name = line[3:].strip()
            if RESOURCES.match(name):
                chapter["resources"] = (name, [])
                section = None
                continue
            section = {"heading": None if name.lower() == "intro" else name, "paras": []}
            chapter["sections"].append(section)
            continue
        if chapter["resources"] and section is None:
            if stripped:
                m = RESOURCE.match(stripped)
                if m:
                    chapter["resources"][1].append((m.group(1), m.group(2)))
                else:
                    warnings.append(f"line {n}: not a '- [title](url)' resource, left out")
            continue
        if section is None:
            if PROLOGUE.match(stripped):
                in_prologue = True
            elif not stripped:
                in_prologue = False
            elif not in_prologue:
                warnings.append(f"line {n}: text before the first '##' section, left out")
            continue
        if not stripped:
            flush()
        elif line.startswith("### "):
            flush()
            section["paras"].append(("h3", line[4:].strip()))
        else:
            if UNSUPPORTED.match(stripped):
                warnings.append(f"line {n}: code, quote or table markup, copied as plain text")
            buf.append(stripped)
    flush()
    return chapter, warnings


def blocks_of(section):
    blocks, text = [], []

    def flush_text():
        if text:
            blocks.append(("text", "\n\n".join(text)))
            text.clear()

    for kind, para in section["paras"]:
        if kind == "text":
            text.append(clean(para))
            continue
        flush_text()
        if kind == "patch":
            blocks.append(("patch", "PATCH, build by hand:\n" + clean(para)))
        else:
            blocks.append(("h3", clean(para)))
    flush_text()
    return blocks


def gap_after(prev):
    if prev is None:
        return 0
    return 6 if prev in ("h2", "h3") else GAP


def heading_width(text, px_per_char):
    return max(150, min(BODY_W, round(len(text) * px_per_char) + 40))


def layout(chapter):
    pads = []
    col, y = 0, TOP_Y
    prev = None

    for i, section in enumerate(chapter["sections"]):
        shares_column = i == 1 and chapter["sections"][0]["heading"] is None
        if i > 0 and not shares_column:
            col += 1
            y, prev = TOP_Y, None
        x = COL_X + col * COL_STEP

        if section["heading"]:
            y += gap_after(prev)
            heading = clean(section["heading"])
            pads.append(pad(x, y, heading_width(heading, 11), 31, heading, 15))
            y, prev = y + 31, "h2"

        for kind, text in blocks_of(section):
            y += gap_after(prev)
            if kind == "h3":
                pads.append(pad(x, y, heading_width(text, 8.5), 25, text, 12))
                h = 25
            else:
                h = body_height(text)
                pads.append(pad(x, y, BODY_W, h, text, 9))
            y, prev = y + h, kind

    if chapter["resources"]:
        name, links = chapter["resources"]
        x = COL_X + col * COL_STEP + 9
        top = y = y + GAP + 20
        boxes = [(x, y, 216, 25, name, 12, "Comment")]
        y += 31
        for title, url in links:
            title = clean(title)
            boxes.append((x, y, max(197, len(title) * 7 + 20), 19, title, 9, "Comment"))
            boxes.append((x, y + 19, max(197, len(url) * 6 + 30), 19, url, 9, "Link"))
            y += 50
        bottom = max(b[1] + b[3] for b in boxes) + 21
        widest = max(b[2] for b in boxes)
        pads.append(overlay(x - 1, top - 18, widest + 17, bottom - (top - 18)))
        pads += [pad(*b) for b in boxes]
    return pads


def file_name(chapter) -> str:
    title = re.sub(r"\s*&\s*", " and ", chapter["title"])
    title = re.sub(r'[<>"/\\|?*]', "", re.sub(r"\s*:\s*", " - ", title)).strip(" .")
    return f"Explanation {chapter['num']:02d}. {title}.vl"


def holds_patch_work(text: str) -> bool:
    return re.search(r'^\s*(<Node (?!Name="Application")|<Link )', text, re.M) is not None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters", nargs="*", type=int)
    ap.add_argument("--part", default="part-v")
    ap.add_argument("--into-help", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    drafts = WIP / args.part
    if not drafts.is_dir():
        sys.exit(f"No drafts folder {drafts}")

    found, chapters = {}, []
    for path in sorted(drafts.glob("*.md")):
        chapter, warnings = parse_draft(path)
        if chapter is None:
            print(f"  not a chapter: {path.name}")
            continue
        if chapter["num"] in found:
            print(f"  skipped {path.name}: chapter {chapter['num']} is already in {found[chapter['num']]}")
            continue
        found[chapter["num"]] = path.name
        chapters.append((path, chapter, warnings))

    if args.into_help:
        folders = {doc.parent for num in found
                   for doc in (REPO / "help").glob(f"*/Explanation {num:02d}. *.vl")}
        if len(folders) != 1:
            names = ", ".join(sorted(f.name for f in folders)) or "none"
            sys.exit(f"No single help folder holds the chapters of {args.part} (found: {names})")
        outdir = folders.pop()
    else:
        outdir = drafts / "patches"

    for path, chapter, warnings in chapters:
        if args.chapters and chapter["num"] not in args.chapters:
            continue

        outdir.mkdir(exist_ok=True)
        target = outdir / file_name(chapter)
        namesakes = [d for d in outdir.glob(f"Explanation {chapter['num']:02d}. *.vl") if d != target]
        if namesakes:
            print(f"  skipped {target.name}: {namesakes[0].name} has the same number, rename it first")
            continue
        doc_id = new_id()
        if target.exists():
            existing = target.read_text(encoding="utf-8-sig")
            if holds_patch_work(existing) and not args.force:
                print(f"  skipped {target.name}: it holds nodes or links (use --force to overwrite)")
                continue
            m = re.search(r'<Document [^>]*?Id="([^"]+)"', existing)
            doc_id = m.group(1) if m else doc_id
        pads = top_strip(f"{chapter['num']}. {chapter['title']}") + layout(chapter)
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(document(doc_id, pads, outdir))
        print(f"  wrote {target.name} ({len(pads) - 6} pads)")
        for w in warnings:
            print(f"    {path.name} {w}")

    missing = sorted(set(args.chapters) - set(found))
    if missing:
        print(f"  no draft for chapter {', '.join(map(str, missing))}")
    if not found:
        print(f"  no chapter drafts in {drafts}")


if __name__ == "__main__":
    main()
