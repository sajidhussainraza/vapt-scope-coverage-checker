"""CLI for VAPT Scope Coverage Checker."""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vapt_scope_coverage_checker.core import analyze

DEMO = json.loads('[{"asset": "app.example.com", "criticality": "critical", "tested": true}, {"asset": "api.example.com", "criticality": "high", "tested": true}, {"asset": "vpn.example.com", "criticality": "critical", "tested": false}, {"asset": "blog.example.com", "criticality": "low", "tested": false}]')

def main(argv=None):
    ap = argparse.ArgumentParser(description="VAPT Scope Coverage Checker - Cyber Legends")
    ap.add_argument("input", nargs="?", help="JSON input file (see examples/sample.json)")
    ap.add_argument("--demo", action="store_true", help="run with built-in demo data")
    ap.add_argument("--output", help="write JSON report to this file")
    args = ap.parse_args(argv)
    data = DEMO if (args.demo or not args.input) else json.loads(Path(args.input).read_text(encoding="utf-8"))
    text = json.dumps(analyze(data), indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
