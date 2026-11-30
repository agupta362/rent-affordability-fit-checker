# Final Presentation Script + Q&A Prep

**Student:** Antriksh Gupta · **App:** Rent Affordability Fit Checker  
**Exam slot:** Tuesday, December 8, 2026 (11:30 am – 2:30 pm)  
**Slides:** [`CIS3400_Final_Showcase_Gupta.pptx`](CIS3400_Final_Showcase_Gupta.pptx) (course template, speaker notes included)  
**Live app:** https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/  
**Backup:** `streamlit run app.py` on the laptop

Total ≈ 6–7 minutes + Q&A. Timings follow the template.

---

## Slide 1 — Title (15 s)
"Hi, I'm Antriksh Gupta. My project is the Rent Affordability Fit Checker, a predictive web app. It tells you whether an apartment is Comfortable, a Stretch, or Too High for your real budget and lifestyle. The QR code goes to my GitHub repo."

## Slide 2 — Problem & Solution (30 s)
"Most rent calculators only check the 30% rule. But two people paying the same rent can have very different budgets — one eats out a lot in an expensive area, another splits rent with a roommate.
My users are students, interns, and early-career renters.
My app predicts a Money Fit label from money **and** lifestyle inputs, and adds things normal calculators don't have: a Place Worth score, reverse advice on how to reach Comfortable, an eat-out stress test, and a saved decision journal."

## Slide 3 — Architecture & Pipeline (1 min)
"The user fills the Streamlit form in `app.py`. The UI doesn't do any math — it passes the values to my `RentFitPredictor` class.
The class validates the inputs, works out my share of the rent, estimates food cost from eat-out level and area prices, and builds 14 features.
Those go into the Random Forest saved in `rent_fit_model.joblib`. I trained it offline on 1,000 synthetic rows with documented label rules; the web app never retrains.
The result comes back to the UI, and `database.py` saves the check to SQLite. That saved data flows back into the UI as filtered history, note search, and a trend chart. It's deployed on Streamlit Community Cloud straight from GitHub."

## Slide 4 — Live Demo (2 min) → switch to the browser
1. Show the green **Trained model loaded** banner.
2. **Custom** defaults → Check rent fit → **Stretch** (90%).
3. **Student** preset → **Comfortable** (rent split by 2, eats out Rarely).
4. **Intern** preset → **Too High**, but **Place Worth 6/6**. "A nice place can still be a bad money fit — that's why there are two scores."
   - Point to the probabilities, the advisor ("eat out Rarely frees about $700/mo"), and the stress test table.
5. Type a journal note → it saves → filter history by **Too High** and search the note → show the trend chart.
6. **Edge case:** set income to **0** → "Monthly income must be positive." Nothing is saved and the old result disappears.

## Slide 5 — Code (1 min)
"This is the heart of the app, `predict()` in `rent_predictor.py`.
First `validate()` checks every input — if income is 0 or rent is negative it raises a `ValueError`, and `app.py` shows that as a red error.
Then `features()` builds the 14 numbers the model was trained on.
The red lines are the key part: `model_feature_row()` builds a one-row DataFrame using the feature list I saved **inside** the joblib file, so the column order always matches training. Then `predict` gives the label and `predict_proba` gives the confidence for each class.
If the model file is ever missing, a documented rule gives a fallback label so the app still works."

## Slide 6 — AI, Challenges & Lessons (1 min 15 s)
"I used ChatGPT, Cursor, and Copilot to scaffold the Streamlit layout, the class, SQLite helpers, and docs. I checked the code with 14 automated tests, hand-worked examples, edge cases, and the live app.
One thing I had to change: the AI used `with sqlite3.connect()`, which commits but does **not** close the connection — my test database stayed locked on Windows. I switched to an explicit `conn.close()`.
My biggest challenge was feature order: training and the app built the columns in a different order. There was no error, just wrong predictions. I caught it by checking known inputs against my rules, and fixed it by saving the feature list inside the model file.
Lessons: test before you trust, keep training and the app in sync, and pin library versions for deployment."

## Slide 7 — Questions (2 min)
"Thank you — the GitHub and live app QR codes are on screen. Happy to take questions."

---

## Q&A prep (questions from the assignment)

**What was the most challenging part of integrating your technologies?**  
Keeping the model and the app in sync. The training script and `RentFitPredictor` built features separately, and once the column order differed the model gave wrong labels with no error. Now the joblib file stores the model **and** its feature list, and the app builds every row from that list. A second integration issue was deployment: a pickled scikit-learn model must be loaded with the same version, so I pinned versions in `requirements.txt`.

**How did you determine whether the AI-generated code was correct?**  
Four ways: (1) 14 automated tests — 9 for the class and database, 5 that run the real Streamlit app headless with `AppTest`; (2) known-answer inputs I calculated by hand from my rules (e.g. 58% burden must be Stretch); (3) edge cases like zero income and negative rent; (4) testing the deployed app in the browser and reading the console.

**Can you describe something AI suggested that you had to change?**  
The SQLite helper used `with sqlite3.connect(...)`. In Python that context manager commits but does not close the connection, so on Windows my temporary test database couldn't be deleted (WinError 32). I replaced it with `try/finally: conn.close()`. Another one: AI-written messages put dollar amounts straight into Streamlit Markdown, and text between two `$` signs rendered as a math formula — I found it in screenshots and escaped the `$`.

**How does your application handle unexpected user input?**  
- Number boxes can't go below 0, and the dropdowns only allow valid choices.  
- `validate()` in the class rejects zero income, negative values, and unknown categories with a clear `ValueError`; the UI shows it as a red message, saves nothing, and clears the old result.  
- Soft warnings: rent share above income, or 5+ people splitting rent.  
- If the model file is missing, the app warns and uses the documented rule instead of crashing.  
- Text in journal notes is escaped before display and saved with parameterized SQL (`?` placeholders), so it can't break the query.

**If you had another month, what would you add?**  
Real rent and food-price data by city, CSV export of history, a hosted database with user accounts so history survives Cloud restarts, and training on real survey data to compare against my rule-based labels.

**How has this project changed your approach to programming?**  
I now design the class and data flow first and keep the UI thin, I write tests early instead of at the end, and I treat AI output as a first draft that I have to verify. Deploying also taught me that "works on my laptop" isn't enough — versions and environments matter.

### Other likely questions
- **Why is the accuracy 100%?** The labels come from documented rules, so a Random Forest can learn them exactly. That shows the pipeline is consistent; it is not a claim about real-world accuracy. The value is the lifestyle features, the dual score, and the decision tools around the model.
- **Why synthetic data?** There's no public dataset with income, rent, eat-out habits, and neighborhood quality per person. Synthetic data with written rules keeps the labels transparent and explainable.
- **Why a Random Forest?** It handles mixed numeric/score features without scaling, gives class probabilities, and is easy to save with joblib.
- **Where is data stored?** SQLite (`data/predictions.db`) through `database.py`. On Streamlit Cloud it's shared and resets on restart — a known limitation.

## Before the exam
1. Open the live app 5 minutes early (it sleeps when idle; ~30 s to wake). Optional: "Reboot app" in the Streamlit dashboard to start with empty history.
2. Have `streamlit run app.py` ready locally in case Wi-Fi fails.
3. Open the PPTX in Presenter View (speaker notes have the script).
