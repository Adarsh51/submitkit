"""SubmitKit — validate student team submissions before upload. Zero dependencies."""
__version__="0.1.0"
import argparse, json, re, sys
from dataclasses import dataclass, asdict
from pathlib import Path

DEFAULT_CONFIG = {
    "pattern": r"^(?P<subject>[A-Z]{2,5})_R(?P<roll>\d{1,3})_(?P<name>[A-Z][a-z]+)_(?P<task>[A-Z][A-Za-z0-9]+)_v(?P<version>\d{2})\.[A-Za-z0-9]+$",
    "subjects": ["PPS", "IKS", "MAT", "CHEM", "MEC"],
    "required_subjects": [],
    "roster": {},
    "ignore": [".gitkeep", "README.md", "manifest.md", "manifest.json"],
}

def _normalize_roll(roll: str) -> str:
    s = str(roll).strip()
    if s[:1].upper() == "R" and s[1:].isdigit():
        return s[1:]
    return s

@dataclass
class FileResult:
    file: str
    ok: bool
    errors: list
    parsed: dict

def load_config(folder: Path):
    cfg = dict(DEFAULT_CONFIG)
    p = folder / "submitkit.json"
    if p.exists():
        cfg.update(json.loads(p.read_text(encoding="utf-8")))
    return cfg

def check_folder(folder):
    folder = Path(folder)
    cfg = load_config(folder)
    rx = re.compile(cfg["pattern"])
    raw_roster = cfg.get("roster") or {}
    roster = {_normalize_roll(k): str(v).strip() for k, v in raw_roster.items()}
    results, seen = [], {}
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.name in cfg.get("ignore", []) or path.name == "submitkit.json":
            continue
        errors, parsed = [], {}
        m = rx.match(path.name)
        if not m:
            errors.append("Name does not match SUBJECT_RollNo_Name_TaskName_vNN.ext")
        else:
            parsed = m.groupdict()
            if cfg.get("subjects") and parsed.get("subject") not in cfg["subjects"]:
                errors.append(f"Unknown subject code: {parsed.get('subject')}")
            if parsed.get("version") == "00":
                errors.append("Version cannot be v00")
            if roster and parsed.get("roll") is not None:
                roll = _normalize_roll(parsed["roll"])
                expected_name = roster.get(roll)
                actual_name = parsed.get("name", "")
                if expected_name is None:
                    errors.append(f"Unknown roll number: R{roll} (not in roster)")
                elif actual_name.lower() != expected_name.lower():
                    errors.append(f"Name mismatch for R{roll}: expected {expected_name}, got {actual_name}")
            key = (parsed.get("subject"), parsed.get("roll"), parsed.get("task"))
            if key in seen:
                errors.append(f"Duplicate task submission, also found: {seen[key]}")
            seen[key] = path.name
        if path.stat().st_size == 0:
            errors.append("File is empty")
        results.append(FileResult(path.name, not errors, errors, parsed))
    present = {r.parsed.get("subject") for r in results if r.parsed}
    missing = [s for s in cfg.get("required_subjects", []) if s not in present]
    return {"folder": str(folder), "total": len(results),
            "passed": sum(r.ok for r in results), "failed": sum(not r.ok for r in results),
            "missing_required_subjects": missing,
            "files": [asdict(r) for r in results]}

def write_manifest(folder, report):
    folder = Path(folder)
    (folder / "manifest.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    lines = ["# Submission Manifest", "",
             f"Files checked: {report['total']} | Passed: {report['passed']} | Failed: {report['failed']}", ""]
    for f in report["files"]:
        lines.append(f"- {'✅' if f['ok'] else '❌'} `{f['file']}`" +
                     ("" if f["ok"] else " — " + "; ".join(f["errors"])))
    if report["missing_required_subjects"]:
        lines += ["", "Missing required subjects: " + ", ".join(report["missing_required_subjects"])]
    (folder / "manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

import argparse, json, sys
from pathlib import Path

def main(argv=None):
    p = argparse.ArgumentParser(prog="submitkit", description="Validate student team submissions before upload.")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="Check a submission folder")
    c.add_argument("folder"); c.add_argument("--manifest", action="store_true", help="Write manifest.md/.json")
    c.add_argument("--json", action="store_true")
    i = sub.add_parser("init", help="Create submitkit.json in a folder"); i.add_argument("folder")
    a = p.parse_args(argv)
    if a.cmd == "init":
        folder = Path(a.folder); folder.mkdir(parents=True, exist_ok=True)
        (folder / "submitkit.json").write_text(json.dumps(DEFAULT_CONFIG, indent=2), encoding="utf-8")
        print(f"Created {folder/'submitkit.json'}"); return 0
    report = check_folder(a.folder)
    if a.manifest: write_manifest(a.folder, report)
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        for f in report["files"]:
            print(("PASS " if f["ok"] else "FAIL ") + f["file"] + ("" if f["ok"] else " — " + "; ".join(f["errors"])))
        print(f"\n{report['passed']}/{report['total']} passed")
        if report["missing_required_subjects"]:
            print("Missing required subjects:", ", ".join(report["missing_required_subjects"]))
    return 0 if report["failed"] == 0 and not report["missing_required_subjects"] else 1

if __name__ == "__main__":
    sys.exit(main())
