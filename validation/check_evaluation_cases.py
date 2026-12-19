"""Development-only checks for evaluation-case fixtures and golden reports."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
CASES_ROOT = Path(__file__).resolve().parent / "evaluation-cases"
REPORT_SCHEMA = json.loads(
    (ROOT / "skills/longshot-human-centered-ui/references/report-schema.json").read_text(encoding="utf-8")
)
EXPECTED_SCHEMA = json.loads((CASES_ROOT / "expected-schema.json").read_text(encoding="utf-8"))

Draft202012Validator.check_schema(REPORT_SCHEMA)
Draft202012Validator.check_schema(EXPECTED_SCHEMA)
report_validator = Draft202012Validator(REPORT_SCHEMA)
expected_validator = Draft202012Validator(EXPECTED_SCHEMA)

TIER_RANK = {"blocks": 0, "harms_trust": 1, "friction": 2, "polish": 3}
REACH_RANK = {"widespread": 0, "common": 1, "situational": 2, "rare": 3}
SEVERITY_RANK = {"critical": 0, "high": 1, "medium": 2, "low": 3}
CONFIDENCE_RANK = {"high": 0, "medium": 1, "low": 2}


def check_ranking(findings: list) -> None:
    incomplete = {f["consequence_tier"] for f in findings if "reach" not in f}

    def key(f):
        tier = f["consequence_tier"]
        reach = 0 if tier in incomplete else REACH_RANK[f["reach"]]
        return (TIER_RANK[tier], reach, SEVERITY_RANK[f["severity"]],
                CONFIDENCE_RANK[f["confidence"]])

    assert findings == sorted(findings, key=key), "incorrect consequence-first order"


def check_order_controls():
    base = dict(consequence_tier="blocks", reach="rare", severity="high", confidence="high")
    for first, second in [
        (base, dict(base, consequence_tier="polish", reach="widespread")),
        (dict(base, reach="common"), dict(base, severity="critical")),
        (dict(base, severity="critical"), base),
        (base, dict(base, confidence="low")),
        (base, dict(consequence_tier="blocks", severity="low", confidence="high")),
    ]:
        check_ranking([first, second])
        try:
            check_ranking([second, first])
        except AssertionError:
            continue
        raise AssertionError("reversed ranking accepted")


def check_case(case_dir: Path) -> None:
    for name in ("request.md", "packet.json", "expected.json", "golden-report.json"):
        assert (case_dir / name).is_file(), f"{case_dir.name}: missing {name}"
    assert (case_dir / "request.md").read_text(encoding="utf-8").strip()
    packet = json.loads((case_dir / "packet.json").read_text(encoding="utf-8"))
    assert isinstance(packet, dict) and packet
    expected = json.loads((case_dir / "expected.json").read_text(encoding="utf-8"))
    expected_validator.validate(expected)
    assert expected["case_id"] == case_dir.name
    report = json.loads((case_dir / "golden-report.json").read_text(encoding="utf-8"))
    report_validator.validate(report)
    ids = {item["id"] for item in report["evidence"]}
    assert len(ids) == len(report["evidence"])
    for item in report["evidence"]:
        assert item["locator"] == "packet.json" and item["provenance"] == "synthetic"
    for section in ("findings", "capabilities", "journeys"):
        for row in report[section]:
            assert set(row["evidence_ids"]) <= ids
    findings = report["findings"]
    assert expected["min_findings"] <= len(findings) <= expected["max_findings"], (
        f"{case_dir.name}: finding count"
    )
    if findings or expected["finding_order"]:
        assert [f["id"] for f in findings] == expected["finding_order"], (
            f"{case_dir.name}: finding id order"
        )
    check_ranking(findings)
    for term in expected["forbidden_finding_title_terms"]:
        lower_term = term.lower()
        for finding in findings:
            assert lower_term not in finding["title"].lower(), (
                f"{case_dir.name}: forbidden term {term!r} in finding title"
            )
    if expected["requires_out_of_scope_section"]:
        notes = report.get("out_of_scope_notes") or []
        assert notes, f"{case_dir.name}: out_of_scope_notes required"
    if not expected["skill_should_apply"]:
        assert not findings, f"{case_dir.name}: skill_should_apply=false requires zero findings"


check_order_controls()
cases = sorted(p for p in CASES_ROOT.iterdir() if p.is_dir() and not p.name.startswith("."))
assert cases, "no evaluation cases found"
for case in cases:
    check_case(case)
print(f"PASS: {len(cases)} evaluation cases - fixtures, golden reports, ranking and scope expectations.")