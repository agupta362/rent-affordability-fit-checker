# Final Presentation Script (~7–8 minutes)

**Student:** Antriksh Gupta  
**App:** Rent Affordability Fit Checker  
**Exam slot:** Tuesday, December 8, 2026 (11:30 am–2:30 pm)

---

## 1) Demo of core functionality (3–5 min)

“Hi, my project is the Rent Affordability Fit Checker, Option 1.

Most rent calculators only use a 30% rule. Mine also includes lifestyle: eating out, neighborhood food cost, extras, roommates, neighborhood quality, and unit condition.

It’s deployed on Streamlit Community Cloud, so anyone can open it from this link.”

*(Open https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/ — confirm green banner that model is loaded. Backup: `streamlit run app.py` locally.)*

“I enter income, rent, utilities, and lifestyle settings, then click **Check rent fit**.

The app returns:
- **Money Fit** — Comfortable, Stretch, or Too High from the trained model  
- **Place Worth** score  
- leftover money, food estimate, burden share  
- Gap-to-Comfortable tips  
- eat-out stress test table  

I can also save a journal note to SQLite, filter history, and compare two listings.”

**Demo order that shows all three labels:**
1. **Custom** defaults ($4,500 income, $1,800 rent, eats out Sometimes) → **Stretch**  
2. **Student** preset ($2,800 income, $1,400 rent split by 2, eats out Rarely) → **Comfortable**  
3. **Intern** preset ($4,500 income, $2,200 rent, eats out Often in a High-cost area) → **Too High**, but Place Worth 6/6 — the dual score shows a nice place can still be a bad money fit. Point to the advisor: switching eat-out to Rarely frees about $700/mo.

---

## 2) Code / architecture / integrations (1–2 min)

“Pipeline:
**Streamlit `app.py` → `RentFitPredictor` → `rent_fit_model.joblib` → results → optional SQLite `database.py`.**

The class validates inputs, derives features like rent share and food spend, then calls the Random Forest model. Training happens offline in `notebooks/train_model_starter.py`; the web app does not retrain.”

---

## 3) Testing, challenges, AI (≈1 min)

“I wrote automated tests in `tests/test_rent_predictor.py` for model loading, validation errors, roommate share, stress test, and SQLite filters. Evidence is in `docs/TESTING.md`.

One challenge was keeping feature order identical between training and inference — I fixed that by exporting the feature list with the joblib file.

I used AI to help scaffold Streamlit and class structure, then tested and modified the code for model loading, probabilities, and SQLite history. I can explain the full pipeline.”

---

## Close

“GitHub: https://github.com/agupta362/rent-affordability-fit-checker  
Live app: https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/ — happy to take questions.”
