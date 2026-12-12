"""Build with the local latexmk configuration and check the bilingual PDF set."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ElementTree

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source"
AUX = SOURCE / ".aux"
OUTPUT = ROOT / "output" / "pdf"
STEMS = ("paper-en", "paper-zh", "significance-en", "significance-zh")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def output(*cmd):
    return subprocess.check_output(cmd, encoding="utf-8")


def build():
    scratch = ROOT / "tmp" / "build"
    scratch.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TZ="UTC", TMPDIR=str(scratch))
    env.setdefault("SOURCE_DATE_EPOCH", "1797033600")
    for stem in STEMS:
        print("Building", stem, flush=True)
        with (scratch / (stem + ".log")).open("w") as log:
            result = subprocess.run(["latexmk", "-interaction=nonstopmode", "-halt-on-error", stem + ".tex"],
                                    cwd=SOURCE, env=env, stdout=log, stderr=subprocess.STDOUT)
        require(result.returncode == 0, f"See tmp/build/{stem}.log")


def labels(stem):
    aux = (AUX / (stem + ".aux")).read_text()
    refs = re.findall(r"^\\newlabel\{([^}]+)\}\{\{(\{?[^{}]+\}?)\}\{(\d+)\}", aux, re.M)
    cite = re.findall(r"^\\citation\{(.*?)\}", aux, re.M)
    bib = re.findall(r"^\\bibcite\{(.*?)\}\{(\d+)\}", aux, re.M)
    require(len(refs) == aux.count("\n\\newlabel{"), "Unrecognized label format")
    if stem.startswith("paper"):
        require({r[0] for r in refs} >= {"thm:main", "eq:ring", "eq:insert", "eq:transportfour",
                                        "eq:shiftvalues", "cor:channel"}, "Missing anchor")
        require({k for k, _ in bib} == set(",".join(cite).split(",")), "Unused or missing reference")
    return refs, cite, bib


def check_pdf(file):
    details = output("pdfinfo", file)
    uris = set(re.findall(r"Annotation\s+(\S+)", output("pdfinfo", "-url", file)))
    require(uris and all(link.startswith("https://") for link in uris), f"{file.name} reference URL")
    require(not re.search(r"^Author:\s*\S", details, re.M), f"{file.name} has an author")
    require("Title:" in details and re.search(r"^JavaScript:\s*no", details, re.M),
            f"{file.name} metadata")
    visible = output("pdftotext", "-layout", file, "-")
    meta = details + output("pdfinfo", "-meta", file) + "\n".join(uris)
    private = re.compile(r"(/Users/|/home/|/private/|/Volumes/|file:/|\.codex\d|"
                         r"\b(?:owner|lacia)\b|"
                         r"(?<!\w)" + re.escape(Path.home().name) + r"(?!\w))", re.I)
    for part in (meta, visible, file.read_bytes().decode("latin1", errors="ignore")):
        require(not private.search(part), f"Review identifying text in {file.name}")
    # Short identifiers occur by chance in compressed font and page streams.
    require(not re.search(r"\bt[0-9]{2,}[a-z0-9]*\b", meta + visible),
            f"Review internal identifier in {file.name}")
    require(not re.search(r"\?\?|\ufffd|\u25a1", visible), f"Check glyphs or references in {file.name}")
    fonts = output("pdffonts", file).splitlines()[2:]
    require(fonts and all(row.split()[-5] == "yes" for row in fonts if row.strip()),
            f"Unembedded font in {file.name}")
    xml = ElementTree.fromstring(output("pdftotext", "-bbox", file, "-"))
    pages = xml.findall(".//{*}page")
    for page_no, page in enumerate(pages, 1):
        width, height = (float(page.get(a)) for a in ("width", "height"))
        words = page.findall(".//{*}word")
        require(words, f"{file.name} blank page {page_no}")
        for word in words:
            x, y, r, b = (float(word.get(a)) for a in ("xMin", "yMin", "xMax", "yMax"))
            require(x > 20 and y > 15 and r < width - 20 and b < height - 15,
                    f"Text near page edge in {file.name}, page {page_no}")
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    print(f"{file.name}   {len(pages)} pages   {len(uris)} URLs   sha256 {digest}")
    return len(pages), uris


def check_pair(kind, directory, check_log):
    evidence = []
    for lang in ("en", "zh"):
        stem = f"{kind}-{lang}"
        if check_log:
            log = (AUX / (stem + ".log")).read_text()
            diagnostics = [s for s in log.splitlines() if re.search(
                r"^!|[Ww]arning:|Missing character|Overfull|Underfull|multiply defined|undefined references", s)]
            require(not diagnostics, f"{stem}\n" + "\n".join(diagnostics[:15]))
        evidence.append(check_pdf(directory / (stem + ".pdf")))
    require(evidence[0] == evidence[1], f"Page count or reference URL mismatch for {kind}")
    if check_log:
        en, zh = (labels(f"{kind}-{lang}") for lang in ("en", "zh"))
        require(en == zh, f"{kind} labels, page references or citation order differ")
        if kind == "paper":
            print(f"Aligned {len(en[0])} numbered anchors and {len(en[2])} bibliography entries.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Compile, check, then refresh the four review PDFs")
    args = parser.parse_args()
    if args.build:
        build()
    for category in ("paper", "significance"):
        check_pair(category, AUX if args.build else OUTPUT, args.build)
    if args.build:
        OUTPUT.mkdir(parents=True, exist_ok=True)
        for identifier in STEMS:
            name = identifier + ".pdf"
            data = (AUX / name).read_bytes()
            destination = OUTPUT / name
            require(not destination.is_symlink(), name)
            if not destination.exists() or destination.read_bytes() != data:
                destination.write_bytes(data)
            require(destination.read_bytes() == data, name)
