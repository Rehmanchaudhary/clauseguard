import pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from clauseguard.core import analyze, simulate_negotiation
from clauseguard.store import Store, hash_password
from clauseguard.ui import PAGE

SAMPLE = pathlib.Path(__file__).resolve().parents[1].joinpath(
    "examples/sample-contract.txt").read_text()
SAFE = ("This agreement between Alpha Ltd and Beta Inc is governed by the laws of Pakistan. "
        "Either party may terminate with 60 days written notice. Total liability shall not exceed "
        "fees paid. Both parties keep confidential information secret. Payment terms are net 30. "
        "Force majeure events excuse performance. Personal data will be protected and encrypted. "
        "Support hours and service level uptime of 99 percent apply.")

class CoreTests(unittest.TestCase):
    def test_sample_is_high_risk(self):
        r = analyze(SAMPLE); self.assertGreaterEqual(r.risk_score, 75); self.assertIn(r.grade, ("High", "Critical"))
    def test_detects_unlimited_liability(self):
        rules = [f["rule"] for f in analyze(SAMPLE).findings]; self.assertIn("unlimited_liability", rules)
    def test_detects_auto_renewal_and_data_use(self):
        rules = [f["rule"] for f in analyze(SAMPLE).findings]
        self.assertIn("auto_renewal", rules); self.assertIn("data_use", rules)
    def test_safe_contract_scores_lower(self):
        self.assertLess(analyze(SAFE).risk_score, analyze(SAMPLE).risk_score)
    def test_protections_detected(self):
        r = analyze(SAFE); self.assertIn("governing_law", r.protections_present)
        self.assertIn("force_majeure", r.protections_present)
    def test_extraction(self):
        r = analyze(SAMPLE); self.assertTrue(any("Acme" in p for p in r.parties))
        self.assertTrue(any("12,000" in a for a in r.amounts))
    def test_playbook_nonempty(self):
        self.assertTrue(analyze(SAMPLE).playbook)
    def test_short_text_rejected(self):
        with self.assertRaises(ValueError): analyze("too short")
    def test_evidence_present(self):
        self.assertTrue(all(f["evidence"] for f in analyze(SAMPLE).findings))

class SimulatorTests(unittest.TestCase):
    def test_scenarios_cover_every_finding_ranked_by_impact(self):
        r = analyze(SAMPLE); s = r.negotiation_simulator
        self.assertEqual(len(s["scenarios"]), len(r.findings))
        impacts = [(x["score_drop"], x["points_removed"]) for x in s["scenarios"]]
        self.assertEqual(impacts, sorted(impacts, reverse=True))
        self.assertEqual([x["rank"] for x in s["scenarios"]],
                         list(range(1, len(s["scenarios"]) + 1)))
    def test_best_single_fix_is_unlimited_liability_with_protection_gain(self):
        best = analyze(SAMPLE).negotiation_simulator["best_single_fix"]
        self.assertEqual(best["rule"], "unlimited_liability")
        self.assertEqual(best["protection_gained"], "liability_cap")
        self.assertEqual(best["points_removed"], best["points"] + 4)
    def test_top_3_combined_beats_any_single_fix(self):
        s = analyze(SAMPLE).negotiation_simulator
        self.assertEqual(len(s["top_3"]["rules"]), 3)
        self.assertLess(s["top_3"]["score_if_fixed"],
                        min(x["score_if_fixed"] for x in s["scenarios"]))
        self.assertEqual(s["top_3"]["score_drop"],
                         s["current_score"] - s["top_3"]["score_if_fixed"])
    def test_capped_score_reports_raw_burn_down(self):
        s = analyze(SAMPLE).negotiation_simulator
        self.assertTrue(s["score_capped"]); self.assertGreater(s["raw_score"], 100)
        self.assertLess(s["best_single_fix"]["raw_score_if_fixed"], s["raw_score"])
    def test_uncapped_projection_and_grade_change(self):
        text = (SAFE + " This agreement will automatically renew each year. "
                "The client accepts unlimited liability for all losses.")
        r = analyze(text); s = r.negotiation_simulator
        self.assertFalse(s["score_capped"])
        best = s["best_single_fix"]
        self.assertEqual(best["rule"], "unlimited_liability")
        self.assertEqual(best["score_drop"], 25)
        self.assertEqual(best["score_if_fixed"], r.risk_score - 25)
        self.assertEqual(best["grade_change"], "Moderate -> Low")
        self.assertEqual(s["top_3"]["score_if_fixed"], 0)
    def test_safe_contract_has_nothing_to_simulate(self):
        s = analyze(SAFE).negotiation_simulator
        self.assertEqual(s["scenarios"], []); self.assertIsNone(s["top_3"])
        self.assertIsNone(s["best_single_fix"])
    def test_all_fixes_projection_is_lowest(self):
        s = analyze(SAMPLE).negotiation_simulator
        self.assertLessEqual(s["all_fixes"]["score_if_fixed"],
                             s["top_3"]["score_if_fixed"])
        self.assertEqual(s["all_fixes"]["grade_change"], "Critical -> Low")
    def test_simulator_in_report_dict_and_recomputable_from_dicts(self):
        report = analyze(SAMPLE).to_dict()
        self.assertIn("negotiation_simulator", report)
        again = simulate_negotiation(report["findings"],
                                     report["protections_missing"])
        self.assertEqual(again["top_3"], report["negotiation_simulator"]["top_3"])

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False); self.tmp.close()
        self.store = Store(self.tmp.name)
    def test_signup_login(self):
        self.store.create_user("a@b.com", "password123")
        token, user = self.store.login("a@b.com", "password123")
        self.assertEqual(self.store.user_for_token(token)["email"], "a@b.com")
    def test_wrong_password(self):
        self.store.create_user("a@b.com", "password123")
        with self.assertRaises(ValueError): self.store.login("a@b.com", "wrongpass1")
    def test_password_hashed(self):
        salt, digest = hash_password("password123"); self.assertNotIn("password123", digest)
    def test_usage_limit_free_plan(self):
        self.store.create_user("a@b.com", "password123")
        _, user = self.store.login("a@b.com", "password123")
        report = analyze(SAMPLE).to_dict()
        for _ in range(5): self.store.save_analysis(user, "t", report)
        with self.assertRaises(PermissionError): self.store.save_analysis(user, "t", report)
    def test_history_isolated_per_user(self):
        self.store.create_user("a@b.com", "password123"); self.store.create_user("c@d.com", "password123")
        _, u1 = self.store.login("a@b.com", "password123"); _, u2 = self.store.login("c@d.com", "password123")
        self.store.save_analysis(u1, "mine", analyze(SAMPLE).to_dict())
        self.assertEqual(len(self.store.list_analyses(u2["id"])), 0)

class UiTests(unittest.TestCase):
    def test_premium_sections_present(self):
        for marker in ("Know the risk", "The agent pipeline",
                       "Negotiation Impact Simulator", "Pricing",
                       "Most popular", "ClauseGuard Workspace",
                       "Recent analyses", "Severity breakdown",
                       "Negotiation playbook", "not legal advice"):
            self.assertIn(marker, PAGE)
    def test_pricing_matches_plan_limits(self):
        for marker in ("5 analyses per month", "200 analyses per month",
                       "2,000 analyses per month"):
            self.assertIn(marker, PAGE)
    def test_no_external_assets(self):
        # Zero-dependency/offline promise: no CDN scripts, fonts or images.
        self.assertNotIn("http://", PAGE)
        self.assertNotIn("https://", PAGE)
        self.assertNotIn("<img", PAGE)
    def test_user_content_is_escaped_in_render(self):
        self.assertIn("const esc =", PAGE)
        self.assertIn("esc(a.title)", PAGE)
        self.assertIn("esc(f.evidence)", PAGE)

if __name__ == "__main__":
    unittest.main()
