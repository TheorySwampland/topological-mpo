"""Verify a pinned proof package. An optional local copy stays inside this sidecar."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SIDE = HERE.parent
REPO = SIDE.parents[1]
UNIT = "research/topological-mpo-fusion-splitting-compatibility-lean"
MAIN = "0aec72d8eed3a5860091e50226f292057b75487d"
SUPPLEMENT = "b541077fbabdbca68ccb473f548b7be29220bb84"
RECORD = "93c00ad6a322e65df2db589b2fcabb6c17d6b6c1"
NS = "ResearchAtlas.Atlas0111TopologicalMpoFusionSplittingCompatibility"
NAME = NS + ".fusion_splitting_compatibility"
DEFINITION = NS.replace(".", "/") + "/Definition.lean"
CHALLENGE = "input/atlas/lean/" + NS.replace(".", "/") + "/Challenge.lean"
AUXILIARY = {"output/MPO.lean", "output/MPO/Channel.lean", "output/MPO/Endpoint.lean",
             "output/Supplement.lean"}
AXIOMS = {"Classical.choice", "Quot.sound", "propext"}
KERNELS = {"Lean default", "Lean paranoid", "lean4lean", "nanoda", "con-ron", "con-leche"}
UPSTREAM = {
    "TNLean": ("LionSR/TNLean", "4be0153a42371d519310898e7af23385dd84d729", "TNLean-QICLean"),
    "QICLean": ("LionSR/QICLean", "3dd75e7331b4fd7d5473d3ab213692556afd15a6", "TNLean-QICLean"),
    "TauCeti": ("TauCetiProject/TauCeti", "d91980bdc255e6e50506be147ad9bcb88eb9fcc0", "TauCeti-Mathlib"),
}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def blob(name, revision=RECORD):
    return subprocess.check_output(["git", "cat-file", "blob", f"{revision}:{UNIT}/{name}"], cwd=REPO)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def evidence(files):
    config = json.loads(files["output/comparator.json"])
    require(config["theorem_names"] == [NAME] and set(config["permitted_axioms"]) == AXIOMS,
            "Unexpected comparator configuration")
    for report, expected in [("comparator", {"Lean default"}), ("paranoid", KERNELS)]:
        name = report + ".json"
        data = files["evidence/" + name] = blob("work/check/" + name, SUPPLEMENT)
        result = json.loads(data)
        require(result["judgement"] == "accepted" and result["sandboxed"] is False, name)
        checks = result["report"]
        require(all(checks["config"][k] == v for k, v in config.items()), name)
        require(all(checks[k]["judgement"] == "success" for k in (
            "resolve_dependencies", "build_challenge", "build_solution", "export_challenge",
            "export_solution", "compare_statements", "check_axioms")), name)
        kernels = checks["kernel_reports"]
        require(set(kernels) == expected and all(k["judgement"] == "success"
                                                for k in kernels.values()), name)
    for name, count in [("axiom.log", 25), ("supplement.log", 5)]:
        data = files["evidence/" + name] = blob("work/check/" + name, SUPPLEMENT)
        entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]+)\]", data.decode())
        require(len(entries) == count and all(set(re.split(r",\s*", a)) == AXIOMS
                                               for _, a in entries), name)
        if count == 25:
            require(NAME in dict(entries) and b"Exists.intro 2" in data, name)
        else:
            for decl in ("channel_topological_two", "endpoint_two"):
                require(NS + ".MPO." + decl in dict(entries), name)
    history = blob("work/check/restore.log").decode()
    require(all(f"{k} audit reproduced byte for byte" in history for k in ("Main", "Supplement")),
            "Restoration record is incomplete")
    print("Two accepted historical reports, six paranoid kernel checks, 25 + 5 axiom records.")


def fetch(url):
    return subprocess.check_output(["curl", "--fail", "--silent", "--show-error", "--location",
                                    "--max-time", "35", "--retry", "2", url])


def check_ports(files, online):
    sources = {}
    for name in ("Tensor", "Word", "TauCeti"):
        record = files["output/provenance/" + name].decode()
        for h, path, ranges in re.findall(r"^([a-f0-9]{64})  (\S+\.lean)  (.*)$", record, re.M):
            lines = ranges.split("  →")[0]
            require(re.fullmatch(r"[A-Za-z0-9_/]+\.lean", path), path)
            require(sources.setdefault(path, (h, lines)) == (h, lines), path)
    for key, (project, rev, license_file) in UPSTREAM.items():
        subset = {p: v for p, v in sources.items() if p.startswith(key + "/")}
        require(len(subset) == {"TNLean": 6, "QICLean": 10, "TauCeti": 6}[key], key)
        if online:
            url = f"https://raw.githubusercontent.com/{project}/{rev}/"
            require(fetch(url + "LICENSE") == files["output/license/" + license_file], project)
            for path, (h, ranges) in subset.items():
                data = fetch(url + path)
                require(sha(data) == h, path)
                for lo, hi in re.findall(r"(\d+)–(\d+)", ranges):
                    require(1 <= int(lo) <= int(hi) <= len(data.splitlines()), path)
    print("Verified upstream bytes and three licenses." if online else
          "Indexed 22 distinct upstream source files offline.")


def collect(online):
    files = {}
    locked = blob("work/check/source.sha256").decode().splitlines()
    require(len(locked) == 30, "Source manifest changed")
    for line in locked:
        h, name = line.split("  ", 1)
        require(name.startswith("output/") and ".." not in name and ".lake/" not in name, name)
        data = files[name] = blob(name, SUPPLEMENT)
        require(sha(data) == h and data == blob(name), name)
        if name.endswith(".lean") and name not in AUXILIARY:
            require(data == blob(name, MAIN), name)
    for leaf in ("Tensor", "TauCeti", "Word", "Lake.tsv"):
        name = "output/provenance/" + leaf
        files[name] = blob(name, SUPPLEMENT)
        require(files[name] == blob(name), name)

    files[CHALLENGE] = blob(CHALLENGE, MAIN)
    source = files["output/Solution.lean"]
    require(files[CHALLENGE] == blob(CHALLENGE), CHALLENGE)
    require(files["output/" + DEFINITION] == blob("input/atlas/lean/" + DEFINITION, MAIN), DEFINITION)
    require(source.split(b"theorem ", 1)[1].split(b" := by", 1)[0] ==
            files[CHALLENGE].split(b"theorem ", 1)[1].split(b" := by", 1)[0], "Theorem mismatch")
    require("exact ⟨2, by decide, MPO.compatible_two".encode() in source, "Block length")
    require(('srcDir = "../' + CHALLENGE.rsplit("/", 1)[0] + '"').encode() in files["output/lakefile.toml"],
            "Challenge path")
    visited = set()

    def visit(module):
        if module in visited or module.startswith("Mathlib."):
            return
        path = "output/" + module.replace(".", "/") + ".lean"
        require(path in files and path not in AUXILIARY, module)
        visited.add(module)
        for imported in re.findall(r"^(?:public )?import (\S+)", files[path].decode(), re.M):
            visit(imported)

    visit("Solution")
    require(len(visited) == 16 and NS + ".Definition" in visited, "Solution import closure")
    print("Solution matches its original 16 local modules. Separate supplement matches its audit.")
    evidence(files)
    check_ports(files, online)
    for name in ("README.md", "mapping.md", "NOTICE.md"):
        files[name] = (HERE / name).read_bytes()
    for name, data in files.items():
        require(not re.search(rb"/Users/|/home/|/private/var/|/Volumes/|\.codex\d|\.git/config", data), name)
        if name.endswith(".lean") and name != CHALLENGE:
            require(not re.search(rb"\b(sorry|admit|axiom|sorryAx|native_decide)\b", data), name)
    files[".gitignore"] = b"/output/.lake/\n"
    files["SHA256SUMS"] = "".join(f"{sha(files[p])}  {p}\n" for p in sorted(files)).encode()
    return files


def stage(files):
    scratch = SIDE / "tmp"
    scratch.mkdir(exist_ok=True)
    require(scratch.resolve().parent == SIDE and not scratch.is_symlink(), "Unexpected scratch path")
    dest = Path(tempfile.mkdtemp(prefix="lean-", dir=scratch))
    for name, data in files.items():
        path = dest / name
        path.parent.mkdir(exist_ok=True, parents=True)
        with path.open("xb") as out:
            out.write(data)
        require(path.read_bytes() == data, name)
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", data.decode()):
                if not link.startswith("https://"):
                    require(link.split("#")[0] in files, f"Missing link {link}")
    print(f"Local review copy: {dest.relative_to(SIDE)} ({len(files)} files)")


if __name__ == "__main__":
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--stage", action="store_true", help="Create a new local review copy")
    options.add_argument("--upstream", action="store_true", help="Download the cited public source files for comparison")
    args = options.parse_args()
    package = collect(args.upstream)
    if args.stage:
        stage(package)
