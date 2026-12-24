![VAPT Scope Coverage Checker banner](assets/banner.png)

# VAPT Scope Coverage Checker

Compares the agreed VAPT scope against assets actually tested, reports coverage percentage, lists untested assets and flags untested critical assets that would invalidate a clean report conclusion.

![Cyber Legends logo](assets/cyber-legends-logo.png)

**Cyber Legends** - Imagin The Possibility - https://cyberlegends.org - info@cyberlegends.org
Author: Sajid Hussain Raza, Co-founder and Director, Cyber Legends, Lahore.
Domain: VAPT | Topics: `vapt` `penetration-testing` `scope` `coverage` `audit` `cybersecurity` `python`

## Sample output chart

![Sample chart](assets/chart.png)

## Quick start

No dependencies. Python 3.9+.

```bash
git clone https://github.com/sajidhussainraza/vapt-scope-coverage-checker.git
cd vapt-scope-coverage-checker
python3 src/vapt_scope_coverage_checker/cli.py --demo
python3 src/vapt_scope_coverage_checker/cli.py examples/sample.json --output report.json
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Input format

See `examples/sample.json`. The CLI accepts a JSON file in that shape and prints a JSON report. Use `--output report.json` to save it for audit evidence or GRC tooling.

## Standards mapping

- **NIST SP 800-115** - Scoping and rules of engagement
- **OWASP WSTG** - Test scope definition
- **ISO/IEC 27001:2022 A.8.8** - Technical vulnerability management
- **PCI DSS v4.0 Req. 11.4** - Penetration testing scope

Full table: [docs/standards-mapping.md](docs/standards-mapping.md)

## Why this exists

Security, GRC and audit teams repeat this analysis in spreadsheets before every assessment. This tool makes it repeatable, testable and evidence-friendly: same input, same output, every time.

## Responsible use

Use only on systems and data you own or are authorized to assess. This tool performs no scanning and makes no network calls. Outputs support professional judgement; they do not replace a certified auditor, assessor or legal advice.

## License

MIT - see [LICENSE](LICENSE). Security reports: [SECURITY.md](SECURITY.md).
