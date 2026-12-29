# ClauseGuard

[![Tests](https://github.com/Rehmanchaudhary/clauseguard/actions/workflows/tests.yml/badge.svg)](https://github.com/Rehmanchaudhary/clauseguard/actions/workflows/tests.yml)
[![CodeQL](https://github.com/Rehmanchaudhary/clauseguard/actions/workflows/codeql.yml/badge.svg)](https://github.com/Rehmanchaudhary/clauseguard/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Dependencies: none](https://img.shields.io/badge/Dependencies-none-brightgreen.svg)](#quick-start-free-local)
[![Live demo](https://img.shields.io/badge/Live%20demo-Vercel-black.svg)](https://clauseguard-bay-xi.vercel.app)

**Know the risk before you sign.** ClauseGuard is a SaaS-style, multi-agent
contract risk copilot for freelancers, startups, and legal operations teams.
Paste a contract and five specialised agents return an evidence-backed risk
report with a negotiation playbook — in seconds, fully offline. The fifth
agent, the **Negotiation Impact Simulator**, answers the question other
review tools leave open: *what is each fix actually worth?*

> ClauseGuard is a contract review aid, not legal advice.

**Live demo:** https://clauseguard-bay-xi.vercel.app — sign in with the demo account `demo@clauseguard.app` / `demo12345`, load the sample contract, and run the multi-agent review.

## Why this exists

Contract review tools are usually enterprise-priced, cloud-only, and opaque.
ClauseGuard takes inspiration from the open-source legal-tech ecosystem
(contract clause extraction in projects such as OpenContracts, clause-risk
categories popularised by the CUAD benchmark, and self-hosted SaaS patterns
from tools such as Documenso) and improves on that idea for individuals:

- **Original implementation** — no code or text copied from other projects.
- **Offline by default** — deterministic agents, zero dependencies, no API
  key, no paid service. Contracts never leave your machine in the demo.
- **Evidence, not vibes** — every finding quotes the exact clause and gives
  a concrete negotiation ask.
- **Negotiation Impact Simulator** — every finding is re-scored as if fixed,
  ranked by score drop, so you negotiate the highest-value clause first
  instead of working through a flat list of warnings.
- **SaaS product shape** — accounts, workspaces, plan limits, usage
  metering, analysis history, and an audit log, ready for a free tier.

## The agent pipeline

| Agent | Job |
|---|---|
| Extractor | Clauses, parties, dates, amounts, obligations |
| Risk | 12 risky-clause patterns (unlimited liability, auto-renewal, IP assignment, data use, …) with severity and evidence |
| Compliance | Checklist of standard protections present vs missing |
| Summary | Extractive summary and a prioritised negotiation playbook |
| Simulator | Negotiation Impact Simulator: projected score/grade if each risky clause were fixed, ranked by impact |

Output: a 0–100 risk score with grade, findings, missing protections,
extracted facts, negotiation steps, and the simulator's what-if ranking.

## Negotiation Impact Simulator

Most contract tools hand you a flat list of warnings. ClauseGuard's
simulator re-scores the contract as if each risky clause were fixed the
recommended way — including the standard protection some fixes add back
(for example, capping unlimited liability also restores a liability cap) —
then ranks every fix by how much it drops the score. It also shows the
combined effect of winning the top three points, so you know where to spend
your negotiating capital first. Projections reuse the report's own scoring
model, so they always reconcile with the headline score; for contracts
whose raw risk exceeds the 100-point cap, the raw burn-down is shown too.

On the bundled sample contract (score **100, Critical**, 157 raw points):

| Rank | Fix this clause | Raw risk if fixed | Also restores |
|---|---|---|---|
| 1 | Unlimited liability | 157 → 128 | Liability cap |
| 2 | Broad data use | 157 → 137 | Data protection |
| 3 | One-sided indemnity | 157 → 137 | — |

Winning all three drops the headline score to **88**; fixing every finding
projects **16 (Low)**. The same data is in every API report under
`negotiation_simulator`, and for a saved analysis at
`GET /api/analyses/<id>/simulator`.

## Quick start (free, local)

```bash
git clone https://github.com/Rehmanchaudhary/clauseguard.git
cd clauseguard
python -m clauseguard.app
# open http://localhost:8000
# demo account: demo@clauseguard.app / demo12345
```

No installs required — Python 3.10+ standard library only (SQLite included).
Click **Load sample contract**, then **Run multi-agent review**.

## API

```bash
curl -X POST localhost:8000/api/login -H 'Content-Type: application/json' \
  -d '{"email":"demo@clauseguard.app","password":"demo12345"}'

curl -X POST localhost:8000/api/analyze \
  -H 'Content-Type: application/json' -H 'Authorization: Bearer <token>' \
  -d '{"title":"MSA","text":"<contract text>"}'
```

Endpoints: `POST /api/signup`, `POST /api/login`, `GET /api/me`,
`POST /api/analyze`, `GET /api/analyses/<id>`,
`GET /api/analyses/<id>/simulator`, `GET /api/health`. Every analysis
report includes a `negotiation_simulator` object with per-clause what-if
scenarios, the best single fix, and the combined top-3 projection.

## Plans and metering

| Plan | Analyses / month | Seats |
|---|---|---|
| Free | 5 | 1 |
| Pro | 200 | 10 |
| Team | 2,000 | 50 |

Limits are enforced server-side; exceeding a plan returns HTTP 402 with an
upgrade signal. Passwords are PBKDF2-hashed; sessions expire after 7 days;
analyses are isolated per account.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Roadmap

- Bring-your-own-key LLM agent for deeper clause reasoning (optional,
  clearly labelled; offline mode stays the default)
- PDF/DOCX ingestion and redline export
- Team workspaces, shared playbooks, Stripe billing on the free tier first
- Clause library benchmarks against public datasets such as CUAD

## Licence

MIT
