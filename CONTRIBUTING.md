# Contributing to ClauseGuard

Thank you for your interest in improving ClauseGuard. Contributions of all
sizes are welcome: new risk rules, better recommendations, bug fixes, tests,
and documentation.

## Ground rules

- **Zero dependencies.** The project runs on the Python 3.10+ standard
  library only. Please do not add runtime dependencies.
- **Offline by default.** The demo and tests must never require an API key,
  a paid service, or network access.
- **Original code only.** Do not copy code or text from other projects.
  Inspiration is fine; credit it in the README.
- **Not legal advice.** ClauseGuard is a review aid. Wording in findings and
  recommendations should stay practical and must not present output as legal
  advice.
- **Honest claims.** Scores and simulator projections must reconcile with
  the scoring model in `clauseguard/core.py`.

## Development setup

```bash
git clone https://github.com/Rehmanchaudhary/clauseguard.git
cd clauseguard
python -m clauseguard.app        # http://localhost:8000
python -m unittest discover -s tests -v
```

No installs are required.

## Making a change

1. Open an issue first for larger changes so the direction can be agreed.
2. Create a branch from `main`.
3. Add or update tests for every behaviour change. New risk rules need a
   detection test and, where relevant, a Negotiation Impact Simulator test.
4. Make sure the full test suite passes.
5. Open a pull request describing what changed, why, and how it was tested.

## Reporting bugs

Use the bug report template and include the contract text pattern that
triggered the problem (redact anything confidential), the expected result,
and the actual result.

## Security issues

Please do not open a public issue for a vulnerability. See
[SECURITY.md](SECURITY.md).
