# CIS 3400 – Advanced Programming
## Project 2: Python Application Development

**Student Name:** Antriksh Gupta  
**Project Title:** Rent Affordability Fit Checker  
**Course:** CIS 3400 – Advanced Programming  
**Final Presentation:** December 8, 2026

### ▶ [Open the live app](https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/)

**Live app:** https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/  
**GitHub:** https://github.com/agupta362/rent-affordability-fit-checker  
**Presentation:** [`docs/CIS3400_Final_Showcase_Gupta.pptx`](docs/CIS3400_Final_Showcase_Gupta.pptx) (course template)

![Rent Affordability Fit Checker results](docs/screenshots/02_results_dual_score.png)

---

## Deliverable 3 — where to find each requirement

| Requirement | Where |
|---|---|
| Project description, intended users, key features | [Section 1](#1-project-overview), [Section 2](#2-application-features) |
| Architecture / pipeline diagram | [Section 4](#4-application-architecture) — `docs/architecture.png` |
| Technologies, libraries, services | [Section 3](#3-technologies-used) |
| Installation and execution instructions | [Section 6](#6-installation-and-running-the-application) |
| Testing evidence incl. error / edge cases | [Section 7](#7-testing-and-validation), [`docs/TESTING.md`](docs/TESTING.md), [`docs/test_results.txt`](docs/test_results.txt) |
| AI use disclosure | [Section 8](#8-ai-assisted-development-disclosure), [`docs/AI_USE_STATEMENT.md`](docs/AI_USE_STATEMENT.md) |
| Clickable link to the deployed app | Top of this page and [Section 11](#11-project-links) |
| Screenshots | [Section 10](#10-application-screenshots) |
| Presentation (course template) | [`docs/CIS3400_Final_Showcase_Gupta.pptx`](docs/CIS3400_Final_Showcase_Gupta.pptx) + [`docs/PRESENTATION_SCRIPT.md`](docs/PRESENTATION_SCRIPT.md) |

---

## 1. Project Overview

**Application Name:** Rent Affordability Fit Checker

**Project Option:** Predictive ML Application (Option 1 – Predictive Web Application)

### Problem Statement
Students and early-career renters often can't tell whether an apartment really fits their life, not just the rent number. Most rent calculators apply a flat 30% rule and ignore eating out, neighborhood food prices, extras, roommates, and whether the area and unit are worth the money. This app predicts a rent-fit label — **Comfortable**, **Stretch**, or **Too High** — from money, lifestyle, and place inputs using a trained Random Forest model. It then adds decision tools most calculators don't have. Results are planning guidance only, not financial advice.

### Intended Users
Students, interns, and early-career renters comparing apartments — especially people splitting rent with roommates or with lifestyle spending a generic calculator misses. They use it to decide if a listing fits, see what to change to make it fit, and keep a record of the places they checked.

### Unique Features
1. **Lifestyle-adjusted affordability** — food cost from eat-out habits × neighborhood prices, plus extras, is part of the model's features
2. **Dual scoring** — Money Fit (model) **and** Place Worth (neighborhood + unit condition, 2–6)
3. **Gap-to-Comfortable advisor** — reverse advice: how much to cut and where
4. **Lifestyle stress test** — the same apartment at Rarely / Sometimes / Often eat-out
5. **Roommate share mode** — predicts on *your* share of the rent
6. **Student safety-buffer warning** — alert when leftover money is below your emergency target
7. **Decision journal** — SQLite history with label filter, note search, and a leftover trend chart
8. **Listing compare** — two apartments side by side under the same lifestyle
9. **Quick presets** — Student and Intern profiles for fast demos

## 2. Application Features

- **Money Fit prediction:** the Random Forest returns Comfortable / Stretch / Too High plus the probability of each class.
- **Place Worth score:** a second score for neighborhood quality + unit condition, so "nice but unaffordable" is visible.
- **Advisor and stress test:** shows the monthly cut needed to reach Comfortable and how eating out changes the result.
- **History:** each check (with an optional note) is saved to SQLite and can be filtered, searched, and charted.
- **Validation:** bad input gets a clear message instead of a crash (see [Section 7](#7-testing-and-validation)).

**User flow:** choose a preset (optional) → fill in money, lifestyle, and place inputs → **Check rent fit** → review the dual score, advisor, and stress test → optionally compare a second listing → filter or search saved history.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Application logic and the `RentFitPredictor` class |
| Streamlit | Web interface (forms, metrics, tables, charts) |
| pandas / NumPy | Feature rows, synthetic data generation, history tables |
| scikit-learn | `RandomForestClassifier` for the Money Fit label |
| joblib | Save / load the trained model together with its feature list |
| SQLite (`sqlite3`) | Decision journal / prediction history |
| unittest + Streamlit `AppTest` | Automated class, database, and UI tests |
| Streamlit Community Cloud | Public deployment, auto-deploys from GitHub `master` |
| GitHub | Source control and deployment source |

No external APIs or API keys are used.

### 3b. Synthetic Training Data

The model is trained on **1,000 synthetic rows** (seed 42) generated in `notebooks/train_model_starter.py`:

| Attribute | How it is generated |
|---|---|
| Monthly income | Uniform $2,200 – $12,000 |
| Roommates | 1 – 3 people splitting rent |
| Listed rent | 18% – 55% of income; rent share = listed rent ÷ roommates |
| Utilities | Uniform $50 – $350 |
| Eat-out level, neighborhood food cost | Rarely/Sometimes/Often × Low/Medium/High → food spend from a fixed table ($250 – $1,100) |
| Extras / accessories | Uniform $0 – $400 |
| Neighborhood quality, unit condition | 1 – 3 each → Place Worth = sum (2 – 6) |

**Target (`fit_label`)** from total burden ÷ income: ≤ 45% → Comfortable, ≤ 60% → Stretch, above 60% → Too High. A Stretch with weak Place Worth (≤ 2) becomes Too High.

**Missing data:** none in training (generated data). In the app every required input must be present; the form always supplies a value and `validate()` rejects anything invalid instead of guessing.

The model learns 14 derived features (rent share, housing cost, food spend, burden ratios, scores). Test accuracy is 1.00 ([`docs/prototype_metrics.txt`](docs/prototype_metrics.txt)) because labels follow documented rules — the model is checked for consistency with those rules, not real-world accuracy.

## 4. Application Architecture

![Application architecture](docs/architecture.png)

### How the Application Works
1. The user fills in money, lifestyle, and place inputs (or picks a preset) in the Streamlit form (`app.py`).
2. `app.py` passes the values to `RentFitPredictor.predict()` — the UI holds no prediction logic.
3. The class validates input, works out the rent share and food cost, and builds 14 features in the exact training order.
4. The Random Forest in `models/rent_fit_model.joblib` predicts the Money Fit label and class probabilities (trained offline; the app never retrains).
5. The dual score, advisor, stress test, and optional listing compare are displayed.
6. `database.py` saves the check to SQLite; saved history feeds back into the UI as filters, note search, and a trend chart.

### Modules / classes

| Component | Role |
|---|---|
| `app.py` | Streamlit UI: form, presets, results, compare, history |
| `rent_predictor.py` / `RentFitPredictor` | Validate, build features, predict, advisor, stress test |
| `database.py` | SQLite save / list / filter / summary |
| `notebooks/train_model_starter.py` | Generate synthetic data, train, export model |
| `models/rent_fit_model.joblib` | Trained model + feature list |
| `tests/` | Automated tests |

## 5. Project Structure

```text
rent-affordability-fit-checker/
├── app.py                      # Streamlit app (entry point)
├── rent_predictor.py           # RentFitPredictor class
├── database.py                 # SQLite helpers
├── requirements.txt            # pinned versions (match the trained model)
├── models/rent_fit_model.joblib
├── notebooks/train_model_starter.py
├── tests/
│   ├── test_rent_predictor.py  # class + database tests
│   └── test_app_ui.py          # Streamlit UI tests (AppTest)
├── data/                       # training CSV + local SQLite db (git-ignored)
├── .streamlit/config.toml
└── docs/
    ├── architecture.png
    ├── screenshots/            # live app screenshots
    ├── TESTING.md, test_results.txt, prototype_metrics.txt
    ├── AI_USE_STATEMENT.md
    ├── CIS3400_Final_Showcase_Gupta.pptx, PRESENTATION_SCRIPT.md
    └── qr_github.png, qr_live_app.png
```

## 6. Installation and Running the Application

**Easiest:** open the [live app](https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/) — nothing to install. (If it has been idle it takes about 30 seconds to wake up.)

**Run locally:**

### Step 1: Clone the repository
```bash
git clone https://github.com/agupta362/rent-affordability-fit-checker.git
cd rent-affordability-fit-checker
```

### Step 2: Install dependencies
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

### Step 3: Run the application
```bash
streamlit run app.py
```
The app opens at http://localhost:8501. The trained model is included, so no setup is needed. To retrain: `python notebooks/train_model_starter.py`.

### Step 4 (optional): Run the tests
```bash
python -m unittest tests.test_rent_predictor tests.test_app_ui -v
```

No passwords, API keys, or secrets are needed or committed.

## 7. Testing and Validation

Full write-up: [`docs/TESTING.md`](docs/TESTING.md) · latest output: [`docs/test_results.txt`](docs/test_results.txt) (**14 tests, all pass**)

| Test | Expected Result | Actual Result |
|---|---|---|
| Normal input (Custom defaults) | Model-backed label + probabilities | Pass — Stretch (90%), Place Worth 4/6 |
| Presets | Student → Comfortable, Intern → Too High | Pass (automated UI test) |
| **Invalid input: income $0** | Helpful error, no crash, nothing saved | Pass — "Monthly income must be positive." |
| **Invalid input: negative rent** | `ValueError` from the class | Pass |
| **Error after a valid check** | Old result removed, not shown under the error | Pass |
| Model interaction | `.joblib` loads; predictions use the model | Pass |
| Database interaction | Save, filter by label, search notes | Pass |
| Roommate share | Splitting rent raises leftover | Pass |
| Stress test / listing compare | 3 eat-out rows; side-by-side results | Pass |
| Live deployment | Works on Streamlit Cloud | Pass |

**Edge case on the live app — income set to $0:**

![Edge case: income $0](docs/screenshots/05_edge_case_invalid_income.png)

**Known limitations:** synthetic, rule-based labels (educational, not real lending advice); food cost uses fixed price bands; on Streamlit Cloud the SQLite history is shared by all visitors and resets when the app restarts.

## 8. AI-Assisted Development Disclosure

**AI Tools Used:** ChatGPT, Cursor, GitHub Copilot

### How AI Was Used
AI helped scaffold the Streamlit layout, the `RentFitPredictor` class structure, SQLite helpers, unit tests, deployment setup, and documentation wording. It also helped debug the feature-order mismatch between training and the app.

### How I checked AI-generated code
Unit and UI tests, known-answer inputs worked out by hand from my label rules, edge-case testing, and testing the deployed app in the browser.

### AI suggestions I changed
- Building the model input from a dict → wrong column order → I save the feature list in the `.joblib` file and build rows from it.
- `with sqlite3.connect()` → does not close the connection (Windows file lock in tests) → explicit `conn.close()`.
- Unpinned requirements → risk the server can't load my model → pinned versions.
- Dollar amounts in Markdown showed as math → escaped `$`.

### Student Contributions
I defined the problem and the unique features, designed the architecture and labeling rules, aligned training and app features, built the history/compare/preset features, wrote and ran the tests, deployed the app, and prepared the presentation.

**Student statement:** I reviewed, tested, and can explain the code and technologies used in my application, including code developed with AI assistance.

Full statement: [`docs/AI_USE_STATEMENT.md`](docs/AI_USE_STATEMENT.md)

## 9. Challenges and Lessons Learned

**Challenge 1 — feature order:** training and the app built features in different orders, so the model gave wrong labels with no error. **Solution:** save the feature list inside the joblib file and build every prediction row from it.

**Challenge 2 — rent-only rules miss real life:** **Solution:** food and extras are model features, and a second Place Worth score separates "nice" from "affordable".

**Challenge 3 — deployment:** the saved model depends on the scikit-learn version. **Solution:** pin exact library versions in `requirements.txt`.

**Skills learned:** packaging an ML model inside a Python class, Streamlit session state, SQLite persistence, unittest and Streamlit `AppTest`, and deploying to Streamlit Community Cloud.

## 10. Application Screenshots

All screenshots are from the live app on Streamlit Community Cloud.

**Main interface — money, lifestyle, and place inputs (Intern preset):**

![Main application interface](docs/screenshots/01_input_form.png)

**Result — dual score, advisor, and eat-out stress test:**

![Dual score result](docs/screenshots/02_results_dual_score.png)

**Compare two listings:**

![Compare listings](docs/screenshots/03_compare_listings.png)

**SQLite history with filters and leftover trend chart:**

![History and trend](docs/screenshots/04_history_trend.png)

## 11. Project Links

**GitHub Repository:** https://github.com/agupta362/rent-affordability-fit-checker  
**Deployed Application:** https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/  
**Presentation:** [`docs/CIS3400_Final_Showcase_Gupta.pptx`](docs/CIS3400_Final_Showcase_Gupta.pptx)  
**Presentation script + Q&A prep:** [`docs/PRESENTATION_SCRIPT.md`](docs/PRESENTATION_SCRIPT.md)

## 12. Future Improvements

1. Real rent and food-price data by city instead of fixed bands
2. Export saved history to CSV
3. Hosted database (e.g. Postgres) so history survives Cloud restarts, with per-user accounts
4. Train on real survey data and compare against the rule-based labels

---

### Documentation Timeline

- **Deliverable 1 – Nov 16:** Proposal / design README sections  
- **Deliverable 2 – Nov 23:** Working prototype + integrations + status  
- **Deliverable 3 – Dec 8:** Completed app, testing evidence, AI statement, presentation  
