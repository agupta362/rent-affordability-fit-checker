"""UI tests for app.py using Streamlit's AppTest (runs the app headless, no browser)."""

from __future__ import annotations

import logging
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")

# AppTest runs the script outside a server, which logs a harmless "missing ScriptRunContext" warning.
logging.getLogger("streamlit.runtime.scriptrunner_utils.script_run_context").addFilter(
    lambda record: "missing ScriptRunContext" not in record.getMessage()
)


def run_app() -> AppTest:
    at = AppTest.from_file(APP, default_timeout=60).run()
    at.checkbox[0].uncheck().run()  # keep tests out of the real history database
    return at


class AppUiTests(unittest.TestCase):
    def test_app_loads_with_model_banner(self) -> None:
        at = run_app()
        self.assertEqual(len(at.exception), 0)
        self.assertTrue(any("Trained model loaded" in s.value for s in at.success))

    def test_zero_income_shows_error_and_no_result(self) -> None:
        at = run_app()
        at.number_input(key="income").set_value(0.0).run()
        at.button[0].click().run()
        self.assertEqual([e.value for e in at.error], ["Monthly income must be positive."])
        self.assertFalse(any(m.label == "Money Fit" for m in at.metric))
        self.assertEqual(len(at.exception), 0)

    def test_error_clears_previous_result(self) -> None:
        at = run_app()
        at.button[0].click().run()
        self.assertTrue(any(m.label == "Money Fit" for m in at.metric))
        at.number_input(key="income").set_value(0.0).run()
        at.button[0].click().run()
        self.assertFalse(any(m.label == "Money Fit" for m in at.metric))

    def test_presets_cover_all_three_labels(self) -> None:
        expected = {
            "Custom": "Stretch",
            "Student (budget, rarely eats out)": "Comfortable",
            "Intern (eats out often, expensive area)": "Too High",
        }
        for preset, label in expected.items():
            with self.subTest(preset=preset):
                at = run_app()
                at.selectbox[0].select(preset).run()
                at.button[0].click().run()
                money_fit = next(m.value for m in at.metric if m.label == "Money Fit")
                self.assertEqual(money_fit, label)

    def test_dollar_amounts_are_escaped_for_markdown(self) -> None:
        at = run_app()
        at.selectbox[0].select("Intern (eats out often, expensive area)").run()
        at.button[0].click().run()
        tips = [m.value for m in at.markdown if "rent share near" in m.value]
        self.assertTrue(tips)
        self.assertIn("\\$565", tips[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
