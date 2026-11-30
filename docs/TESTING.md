# Testing Evidence — Deliverable 3

**Project:** Rent Affordability Fit Checker  
**Student:** Antriksh Gupta  
**Live app:** https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/

## How to run the tests

```bash
cd rent-affordability-fit-checker
python -m unittest tests.test_rent_predictor tests.test_app_ui -v
```

Latest run: **14 tests, all pass** — full output in [`test_results.txt`](test_results.txt).

## 1. Automated tests: prediction class + database (`tests/test_rent_predictor.py`)

| Test | What it checks | Result |
|---|---|---|
| `test_model_file_loads` | `rent_fit_model.joblib` loads | Pass |
| `test_normal_prediction_model_backed` | Normal inputs return a label + class probabilities from the model | Pass |
| `test_invalid_income_raises` | **Edge case:** income ≤ 0 raises `ValueError` | Pass |
| `test_negative_rent_raises` | **Edge case:** negative rent raises `ValueError` | Pass |
| `test_roommate_share_reduces_rent_burden` | 2 roommates halves rent share and raises leftover | Pass |
| `test_high_eat_out_increases_food_spend` | Eating out Often costs more than Rarely in an expensive area | Pass |
| `test_stress_test_has_three_rows` | Stress test returns Rarely / Sometimes / Often rows | Pass |
| `test_gap_advisor_returns_structure` | Advisor returns its message and suggestions | Pass |
| `test_sqlite_save_and_filter` | SQLite save, label filter, and note search (temporary database) | Pass |

## 2. Automated UI tests: the Streamlit app (`tests/test_app_ui.py`)

These use Streamlit's `AppTest`, which runs `app.py` headless and lets the test click buttons and read what the page shows.

| Test | What it checks | Result |
|---|---|---|
| `test_app_loads_with_model_banner` | App starts with no exceptions and shows "Trained model loaded" | Pass |
| `test_zero_income_shows_error_and_no_result` | **Edge case:** income $0 shows "Monthly income must be positive." and no result card | Pass |
| `test_error_clears_previous_result` | **Edge case:** after a valid check, an invalid one removes the old result so it can't be mistaken for a new answer | Pass |
| `test_presets_cover_all_three_labels` | Custom → Stretch, Student → Comfortable, Intern → Too High | Pass |
| `test_dollar_amounts_are_escaped_for_markdown` | Dollar amounts are escaped so Streamlit shows "$565" instead of a math formula | Pass |

## 3. Edge cases and unexpected input

| Input | What the app does |
|---|---|
| Income = $0 | Red error "Monthly income must be positive."; nothing saved; old result cleared |
| Negative rent, utilities, or extras | Number boxes have a minimum of 0; the class also rejects negatives with `ValueError` |
| Eat-out / area / condition outside the allowed list | Not possible from the dropdowns; the class still validates and raises `ValueError` |
| Rent share higher than income | Yellow warning before the check: expect a Too High result |
| 5+ people splitting rent | Blue info note to confirm everyone really splits the rent |
| Model file missing | App shows a warning and uses the documented burden rule, so it still works |
| `$` in a journal note | Escaped, so the note displays as typed |

Screenshot of the zero-income edge case on the live app:

![Edge case: income $0](screenshots/05_edge_case_invalid_income.png)

## 4. Bugs found by testing (and fixed)

| Bug | How it was found | Fix |
|---|---|---|
| Training and app built features in different orders → wrong labels, no error | Known-answer inputs did not match the label rules | Save the feature list inside the `.joblib` file; build every prediction row from it |
| SQLite test database stayed locked on Windows (WinError 32) | Unit test cleanup failed | `with sqlite3.connect()` does not close the connection; switched to explicit `conn.close()` in `try/finally` |
| Advisor text like "$565/mo … $565" rendered as a math formula | Reviewing live-app screenshots | Escape `$` before sending text to Streamlit Markdown (`md()` helper) |
| Old result still visible under a new error message | Manual edge-case test on the live app | Clear the stored result when validation fails |
| "Strong place value" label cut off in the result card | Live-app screenshot | Show the score as the value and the label underneath |

## 5. Live deployment check (Streamlit Community Cloud)

Tested on the live app (Nov 29–30, 2026):

| Scenario | Result |
|---|---|
| App loads on Cloud | Pass — green "Trained model loaded" banner |
| Custom defaults → Check rent fit | Pass — **Stretch** (90%), Place Worth 4/6, leftover $1,900 |
| Student preset → Check rent fit | Pass — **Comfortable**, Place Worth 4/6 |
| Intern preset → Check rent fit | Pass — **Too High** (96%), Place Worth 6/6, advisor: eat out Rarely frees $700/mo |
| Save with journal note → filter + search history | Pass — saved row appears; label counts update |
| Compare two listings | Pass — Listing B leaves more leftover ($1,040 vs $840) |
| Income $0 | Pass — error shown, nothing saved |
| Browser console | No app errors (only Streamlit Cloud platform analytics messages) |

## 6. Model training metrics

See [`prototype_metrics.txt`](prototype_metrics.txt). Accuracy is very high because the synthetic labels follow documented burden rules; the model is checked for *consistency* with those rules, not for real-world accuracy.

## Known limitations

- Food spend uses documented eat-out × neighborhood price bands, not real local prices.
- Synthetic training labels are rule-based for education, not real lending decisions.
- On Streamlit Cloud the SQLite history is shared by all visitors and resets when the app restarts.
- Results are planning guidance only, not financial advice.
