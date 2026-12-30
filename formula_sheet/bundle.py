"""Build the offline PHY5410 exam reader after compiling PHY5410_Desk.pdf.

From the course root run
    uv run --offline --with pymupdf python formula_sheet/bundle.py
"""

from collections import Counter
from contextlib import ExitStack
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import pymupdf as pdf


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output/pdf"
EXAMS = ROOT / "solutions/exams"
SOURCES = {
    "R": (OUT / "PHY5410_Final.pdf", "复习宝典", 42),
    "L": (ROOT / "lectures/PHY5410-Lecture-Note.pdf", "课程讲义合订本", 296),
    "F": (EXAMS / "2025-12-Final-Solutions.pdf", "2025 年 12 月期末卷", 13),
    "M": (EXAMS / "2026-10-Midterm-Solutions.pdf", "2026 年 10 月期中卷", 9),
}
EXAM_TOC = {
    "F": [(1, "Q1  低维 Dirac 方程"), (3, "Q2  Hubbard 模型与 SO(4) 对称性"),
          (6, "Q3  两自旋耦合、测量与 XY 模型"), (11, "Q4  谐振子的定态与含时微扰"),
          (13, "附录  常用公式")],
    "M": [(1, "Q1  三条公设与简并测量"), (4, "Q2  环境退相干"),
          (5, "Q3  双格 Bose–Hubbard 模型"), (7, "Q4  原子与光场的缀饰态")],
}
# Leave the archived solution text untouched. Point to the two errata notes.
ERRATA = {"F9": 5, "F12": 8}
REFERENCE = re.compile(r"(?<![A-Za-z0-9_])([RLFM])([1-9][0-9]*)(?![A-Za-z0-9_])")


def references(page):
    """Find the exact rectangles of source labels even across font changes."""
    flags = pdf.TEXTFLAGS_RAWDICT & ~pdf.TEXT_PRESERVE_IMAGES
    for block in page.get_text("rawdict", flags=flags)["blocks"]:
        for line in block.get("lines", []):
            chars = [c for span in line["spans"] for c in span["chars"]]
            text = "".join(c["c"] for c in chars)
            for match in REFERENCE.finditer(text):
                # A superscript in a formula such as L² may extract as "L2".
                label_chars = chars[match.start():match.end()]
                baseline = label_chars[0]["origin"][1]
                if any(abs(c["origin"][1] - baseline) > .2 for c in label_chars):
                    continue
                rect = pdf.Rect()
                for c in label_chars:
                    rect |= pdf.Rect(c["bbox"])
                yield match[1], int(match[2]), rect


def rebase(source, dest, offset):
    """Resolve names before merging. Different TeX files reuse names like pg1."""
    kind = dest["kind"]
    if kind == pdf.LINK_URI and dest["uri"].startswith(("https:", "http:", "mailto:")):
        return dict(kind=kind, uri=dest["uri"])
    page = dest.get("page", -1)
    if kind not in (pdf.LINK_NAMED, pdf.LINK_GOTO) or not 0 <= page < len(source):
        raise ValueError(f"Unresolved destination in {source.name}: {dest}")
    point = pdf.Point(dest["to"])
    if kind == pdf.LINK_NAMED:
        # Named TeX destinations use PDF coordinates (origin at bottom left).
        point *= source[page].transformation_matrix
    return dict(kind=pdf.LINK_GOTO, page=offset + page, to=point, zoom=dest.get("zoom", 0))


def index_button(page, label):
    """Stay below the lecture cover's border and above the review headings."""
    x = page.rect.width - 48
    area = pdf.Rect(x - 74, 21, x + 3, 32.5)
    if any(area.intersects(box) for _, box in page.get_bboxlog()):
        raise ValueError(f"Index button would cover material on {label}")
    text = f"<  INDEX 01    /    {label}"
    width = pdf.get_text_length(text, fontname="hebo", fontsize=7.5)
    # The lecture cover is navy. All other source pages have a white margin.
    color = (0.74, 0.96, 0.94) if label == "L1" else (0.05, 0.38, 0.38)
    page.insert_text((x - width, 29), text, fontname="hebo", fontsize=7.5, color=color)
    return area


def erratum_link(page, label):
    sheet_page = ERRATA[label]
    area = pdf.Rect(44, 21, 190, 32.5)
    if any(area.intersects(box) for _, box in page.get_bboxlog()):
        raise ValueError(f"Erratum link would cover material on {label}")
    page.insert_text((48, 29), f"CORRECTION  /  See sheet 0{sheet_page}",
                     fontname="hebo", fontsize=7.5, color=(.59, .25, .09))
    return {"kind": pdf.LINK_GOTO, "from": area, "page": sheet_page - 1, "to": pdf.Point()}


def same_link(original, saved):
    """Allow tiny coordinate roundoff when PDF points are written and reread."""
    if original["kind"] != saved["kind"] or max(map(abs, original["from"] - saved["from"])) > 0.01:
        return False
    if original["kind"] == pdf.LINK_URI:
        return original["uri"] == saved["uri"]
    return original["page"] == saved["page"] and abs(original["to"] - saved["to"]) < 0.01


def verify(path, expected, toc, labels):
    with pdf.open(path) as doc:
        if len(doc) != len(expected) or doc.get_toc() != toc:
            raise ValueError("Merged page count or bookmark destinations changed")
        for page, links, label in zip(doc, expected, labels):
            actual = page.get_links()
            if page.get_label() != label or len(actual) != len(links):
                raise ValueError(f"Page label or number of links changed at {label}")
            for original, saved in zip(links, actual):
                if not same_link(original, saved):
                    raise ValueError(f"Link changed at {label}: {original} -> {saved}")


def build(sheet=OUT / "PHY5410_Desk.pdf", output=OUT / "PHY5410_OpenBook.pdf"):
    sources = {"": (sheet, "开卷快查", 8), **SOURCES}
    toc, labels, rules, offsets = [], [], [], {}
    counts = Counter()
    with ExitStack() as stack:
        merged = stack.enter_context(pdf.open())
        documents = {}
        for key, (path, title, size) in sources.items():
            doc = documents[key] = stack.enter_context(pdf.open(path))
            if len(doc) != size:
                raise ValueError(f"{path}: expected {size} pages, got {len(doc)}")
            offset = offsets[key] = len(merged)
            merged.insert_pdf(doc, links=False)
            prefix = key or "0"
            rules.append(dict(startpage=offset, prefix=prefix, style="D", firstpagenum=1))
            labels.extend(f"{prefix}{i+1}" for i in range(size))
            toc.append([1, f"{key or '01'}   {title}", offset + 1, 0])
            outline = doc.get_toc(simple=False)
            for level, name, _, dest in outline:
                target = rebase(doc, dest, offset)
                toc.append([level+1, name, target["page"]+1, target])
            if not outline:
                for number, name in EXAM_TOC.get(key, []):
                    toc.append([2, name, offset + number, 0])

        expected = []
        for key, doc in documents.items():
            for source in doc:
                page = merged[offsets[key] + source.number]
                links = [{**rebase(doc, item, offsets[key]), "from": item["from"]}
                         for item in source.get_links()]
                if key:
                    label = labels[page.number]
                    if label in ERRATA:
                        links.append(erratum_link(page, label))
                    area = index_button(page, label)
                    links.append({"kind": pdf.LINK_GOTO, "from": area, "page": 0, "to": pdf.Point()})
                else:
                    for code, number, area in references(source):
                        if number > len(documents[code]):
                            raise ValueError(f"Invalid reference {code}{number} on {page.number+1}")
                        target = offsets[code] + number - 1
                        links.append({"kind": pdf.LINK_GOTO, "from": area, "page": target,
                                      "to": pdf.Point()})
                        counts[code] += 1
                expected.append(links)
                for link in links:
                    page.insert_link(link)

        merged.set_metadata({"title": "PHY5410  高等量子力学  |  开卷快查与原文"})
        merged.set_page_labels(rules)
        short_toc = [item[:3] for item in toc]
        merged.set_toc(toc, collapse=1)
        with TemporaryDirectory(dir=output.parent) as tmp:
            candidate = Path(tmp) / output.name
            merged.save(candidate, garbage=2, deflate=True)
            verify(candidate, expected, short_toc, labels)
            candidate.replace(output)
    print(f"Verified {len(labels)} pages, {len(toc)} bookmarks, "
          f"{sum(map(len, expected))} links. Source labels: {dict(counts)}")


if __name__ == "__main__":
    build()
