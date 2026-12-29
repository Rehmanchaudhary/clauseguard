"""ClauseGuard core: multi-agent contract analysis, fully offline.

Pipeline of specialised agents (deterministic, no API key needed):
  ExtractorAgent  -> clauses, parties, dates, money, obligations
  RiskAgent       -> risky clause patterns with severity + evidence spans
  ComplianceAgent -> missing standard protections checklist
  SummaryAgent    -> extractive summary + negotiation playbook
  SimulatorAgent  -> Negotiation Impact Simulator: what-if score/grade
                     if each risky clause were fixed, ranked by impact
An optional bring-your-own-key LLM can be layered later; the demo and
tests never require one.
"""
from __future__ import annotations
import re
from dataclasses import dataclass, field, asdict

RISK_RULES = [
    ("unlimited_liability", "high", 25, r"unlimited liability|liable for all (?:losses|damages)|without limitation.{0,40}liabilit",
     "Liability appears uncapped.", "Cap liability at fees paid in the prior 12 months."),
    ("one_sided_indemnity", "high", 20, r"indemnif\w+.{0,80}(?:all|any) (?:claims|losses|damages)",
     "Broad one-sided indemnity.", "Make indemnity mutual and limited to third-party claims."),
    ("auto_renewal", "medium", 12, r"automatically renew|auto-?renew",
     "Contract auto-renews.", "Add a renewal reminder and a 30-day opt-out window."),
    ("termination_for_convenience", "medium", 12, r"terminate (?:this agreement )?at any time.{0,40}(?:without cause|for convenience|sole discretion)",
     "Counterparty can terminate at will.", "Require 30-90 days written notice for convenience termination."),
    ("ip_assignment", "high", 18, r"(?:all|any) (?:intellectual property|inventions|work product).{0,60}(?:assign|belong|property of)",
     "Broad IP assignment.", "Limit assignment to deliverables paid for; keep background IP."),
    ("non_compete", "medium", 12, r"non-?compete|shall not compete|not engage in.{0,40}competing",
     "Non-compete restriction.", "Narrow scope, geography and duration; carve out existing work."),
    ("late_payment_penalty", "low", 6, r"late (?:fee|payment).{0,40}(\d+(?:\.\d+)?)\s*%",
     "Late-payment penalty present.", "Cap late fees and add a grace period."),
    ("arbitration_waiver", "medium", 10, r"binding arbitration|waiv\w+.{0,30}(?:jury|class action)",
     "Arbitration / jury waiver.", "Confirm venue is acceptable; consider small-claims carve-out."),
    ("confidentiality_perpetual", "low", 6, r"confidential.{0,60}(?:perpetuity|indefinitely|forever)",
     "Perpetual confidentiality.", "Limit confidentiality to 2-5 years after disclosure."),
    ("price_increase", "medium", 10, r"(?:increase|adjust) (?:the )?(?:fees|price|charges).{0,50}(?:at any time|sole discretion|without notice)",
     "Unilateral price increases.", "Cap annual increases (e.g. CPI or 5%) with 60 days notice."),
    ("data_use", "high", 16, r"(?:use|sell|share).{0,40}(?:your data|customer data|personal data).{0,60}(?:third part|marketing|any purpose)",
     "Broad data-use rights.", "Limit data use to providing the service; ban sale of personal data."),
    ("warranty_disclaimer", "low", 6, r"as is|disclaim\w+ all warranties|no warranty",
     "Warranties disclaimed.", "Ask for a basic conformity warranty and remedy."),
]

PROTECTIONS = [
    ("liability_cap", r"liability.{0,60}(?:shall not exceed|capped|limited to)"),
    ("termination_notice", r"terminat\w+.{0,80}(\d+)\s*days.{0,20}notice"),
    ("confidentiality", r"confidential"),
    ("governing_law", r"governed by the laws of"),
    ("force_majeure", r"force majeure"),
    ("data_protection", r"data protection|personal data.{0,40}(?:protect|secure|encrypt)"),
    ("sla_or_support", r"service level|uptime|support hours"),
    ("payment_terms", r"net\s*\d+|payable within \d+ days|payment terms"),
]

@dataclass
class Finding:
    rule: str; severity: str; points: int; evidence: str
    explanation: str; recommendation: str; clause_index: int

# Fixing some clauses the recommended way also adds a standard protection,
# which removes that protection's missing-penalty from the score as well.
PROTECTION_GAIN = {
    "unlimited_liability": "liability_cap",
    "termination_for_convenience": "termination_notice",
    "data_use": "data_protection",
    "confidentiality_perpetual": "confidentiality",
}

MISSING_PROTECTION_POINTS = 4

def grade_for(score: int) -> str:
    return "Low" if score < 25 else "Moderate" if score < 50 else "High" if score < 75 else "Critical"

def _capped(raw: int) -> int:
    return max(0, min(100, raw))

@dataclass
class Report:
    risk_score: int; grade: str; findings: list; protections_present: list
    protections_missing: list; parties: list; dates: list; amounts: list
    obligations: list; summary: list; playbook: list; clause_count: int
    word_count: int
    negotiation_simulator: dict = field(default_factory=dict)
    def to_dict(self): return asdict(self)

def split_clauses(text: str) -> list[str]:
    parts = re.split(r"\n\s*\n|(?<=[.;])\s+(?=[A-Z0-9])", text.strip())
    return [p.strip() for p in parts if len(p.strip()) > 25]

class ExtractorAgent:
    def run(self, text):
        parties = sorted(set(re.findall(r"\b([A-Z][A-Za-z& ]{2,40}?(?:Ltd|Limited|Inc|LLC|Pvt|Corporation|Company))\b", text)))
        dates = sorted(set(re.findall(r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4})\b", text)))
        amounts = sorted(set(re.findall(r"(?:USD|PKR|Rs\.?|\$|€|£)\s?[\d,]+(?:\.\d+)?", text)))
        obligations = [c for c in split_clauses(text) if re.search(r"\b(shall|must|agrees to|undertakes)\b", c, re.I)][:8]
        return parties, dates, amounts, obligations

class RiskAgent:
    def run(self, clauses):
        findings = []
        for i, clause in enumerate(clauses):
            for rule, sev, pts, pattern, expl, rec in RISK_RULES:
                m = re.search(pattern, clause, re.I)
                if m:
                    findings.append(Finding(rule, sev, pts, clause[:220], expl, rec, i))
        return findings

class ComplianceAgent:
    def run(self, text):
        present, missing = [], []
        for name, pattern in PROTECTIONS:
            (present if re.search(pattern, text, re.I) else missing).append(name)
        return present, missing

class SummaryAgent:
    def run(self, clauses, findings):
        ranked = sorted(clauses, key=lambda c: sum(1 for f in findings if f.evidence[:60] in c), reverse=True)
        summary = ranked[:3]
        playbook = []
        for f in sorted(findings, key=lambda x: -x.points):
            if f.recommendation not in playbook:
                playbook.append(f.recommendation)
        return summary, playbook[:6]

def _finding_value(finding, key, default=None):
    return finding.get(key, default) if isinstance(finding, dict) else getattr(finding, key, default)

class SimulatorAgent:
    """Negotiation Impact Simulator.

    Most review tools only list what is wrong. This agent answers the
    negotiator's real question -- "what do I gain if I win this point?" --
    by re-scoring the contract as if each risky clause were fixed the
    recommended way, ranking the fixes by impact, and showing the combined
    effect of winning the top three. Fully deterministic and offline: the
    projection reuses the exact scoring model of the report itself, so the
    numbers always reconcile with the headline score.

    The headline score is capped at 100. For very risky contracts the raw
    (uncapped) points are reported too, so early fixes visibly burn down
    excess risk even before the capped score starts to move.
    """

    def run(self, findings, protections_missing):
        missing = list(protections_missing)
        raw_score = (sum(_finding_value(f, "points", 0) for f in findings)
                     + MISSING_PROTECTION_POINTS * len(missing))
        current_score = _capped(raw_score)
        current_grade = grade_for(current_score)

        def projection(removed_points, gained_protections):
            raw = raw_score - removed_points - MISSING_PROTECTION_POINTS * len(gained_protections)
            score = _capped(raw)
            return {
                "score_if_fixed": score,
                "grade_if_fixed": grade_for(score),
                "score_drop": current_score - score,
                "raw_score_if_fixed": max(0, raw),
                "grade_change": (f"{current_grade} -> {grade_for(score)}"
                                 if grade_for(score) != current_grade else None),
            }

        scenarios = []
        for f in findings:
            rule = _finding_value(f, "rule")
            gained = PROTECTION_GAIN.get(rule)
            gained = [gained] if gained and gained in missing else []
            points = _finding_value(f, "points", 0)
            scenarios.append({
                "rule": rule,
                "severity": _finding_value(f, "severity"),
                "clause_index": _finding_value(f, "clause_index"),
                "points": points,
                "protection_gained": gained[0] if gained else None,
                "points_removed": points + MISSING_PROTECTION_POINTS * len(gained),
                "recommendation": _finding_value(f, "recommendation"),
                **projection(points, gained),
            })
        # Biggest headline drop first; ties broken by raw points removed so
        # capped contracts still rank fixes in true impact order.
        scenarios.sort(key=lambda s: (-s["score_drop"], -s["points_removed"], s["rule"]))
        for rank, scenario in enumerate(scenarios, 1):
            scenario["rank"] = rank

        def combined(selected):
            if not selected:
                return None
            gained = {s["protection_gained"] for s in selected if s["protection_gained"]}
            return {
                "rules": [s["rule"] for s in selected],
                "points_removed": (sum(s["points"] for s in selected)
                                   + MISSING_PROTECTION_POINTS * len(gained)),
                "protections_gained": sorted(gained),
                **projection(sum(s["points"] for s in selected), gained),
            }

        top_3 = combined(scenarios[:3])
        all_fixes = combined(scenarios)

        if not scenarios:
            summary = "No risky clauses found, so there is nothing to simulate."
        elif top_3["score_drop"] > 0:
            summary = (f"Fixing the top {len(top_3['rules'])} clause(s) "
                       f"({', '.join(r.replace('_', ' ') for r in top_3['rules'])}) "
                       f"drops the score from {current_score} ({current_grade}) to "
                       f"{top_3['score_if_fixed']} ({top_3['grade_if_fixed']}).")
        else:
            summary = (f"Score is capped at 100 with {raw_score} raw risk points; "
                       f"fixing the top {len(top_3['rules'])} clause(s) burns raw risk "
                       f"down to {top_3['raw_score_if_fixed']} points before the "
                       f"headline score moves.")

        return {
            "current_score": current_score,
            "current_grade": current_grade,
            "raw_score": raw_score,
            "score_capped": raw_score > 100,
            "scenarios": scenarios,
            "best_single_fix": scenarios[0] if scenarios else None,
            "top_3": top_3,
            "all_fixes": all_fixes,
            "summary": summary,
        }

def simulate_negotiation(findings, protections_missing) -> dict:
    """Public entry point; accepts Finding objects or report finding dicts."""
    return SimulatorAgent().run(findings, protections_missing)

def analyze(text: str) -> Report:
    if not text or len(text.split()) < 20:
        raise ValueError("Contract text is too short to analyse (minimum 20 words).")
    clauses = split_clauses(text)
    parties, dates, amounts, obligations = ExtractorAgent().run(text)
    findings = RiskAgent().run(clauses)
    present, missing = ComplianceAgent().run(text)
    summary, playbook = SummaryAgent().run(clauses, findings)
    score = _capped(sum(f.points for f in findings)
                    + MISSING_PROTECTION_POINTS * len(missing))
    simulator = SimulatorAgent().run(findings, missing)
    return Report(score, grade_for(score), [asdict(f) for f in findings], present, missing,
                  parties, dates, amounts, obligations, summary, playbook,
                  len(clauses), len(text.split()),
                  negotiation_simulator=simulator)
