# AI Use Statement — Deliverable 3

**Student:** Antriksh Gupta  
**Project:** Rent Affordability Fit Checker  
**Course:** CIS 3400 Advanced Programming  

## AI tools used
ChatGPT, Cursor (AI agent and chat), and GitHub Copilot.

## How AI was used
I used AI to help:
- draft the early Streamlit form layout and README structure
- suggest the class organization for `RentFitPredictor`
- draft SQLite helper functions in `database.py`
- troubleshoot feature-order mismatches between training and inference
- draft unit tests and documentation wording for Deliverables 1–3
- set up deployment on Streamlit Community Cloud

## What I personally owned / decided
- The problem, the target users, and the unique feature set (lifestyle-adjusted fit, dual scoring, stress test, Gap-to-Comfortable advisor, roommate share, safety buffer, decision journal)
- The architecture: `app.py` → `RentFitPredictor` → `joblib` model → SQLite
- The labeling rules and synthetic data design
- Which AI suggestions to keep, change, or reject
- The test plan, the demo flow, and the final presentation

## How I checked whether AI-generated code was correct
1. **Unit tests** — 9 tests for the prediction class and database, plus 5 UI tests that run the real app headless (`tests/`).
2. **Known-answer inputs** — I worked out the expected label by hand from my burden rules (for example 58% burden should be Stretch) and compared it to the model.
3. **Edge cases** — zero income, negative values, rent share above income, missing model file.
4. **Live app testing** — I ran the deployed app on Streamlit Cloud, read the screen, and checked the browser console.

## AI suggestions I had to change
| AI suggestion | Problem I found | What I changed |
|---|---|---|
| Build the model input from a dict of features | Column order differed from training → wrong labels with no error | Save the feature list inside the `.joblib` file and build every row in that order |
| `with sqlite3.connect(...) as conn:` in `database.py` | The `with` block commits but does not close the connection, so the test database stayed locked on Windows | Explicit `conn.close()` in `try/finally` |
| Widgets with both `value=` and a session-state key for presets | Streamlit warned that the value was set twice | Set defaults once in `st.session_state`, widgets use only `key=` |
| Unpinned `requirements.txt` | A newer scikit-learn on the server might not load my saved model | Pinned the exact versions the model was trained with |
| Writing dollar amounts straight into Markdown | Text between two `$` signs showed as a math formula | `md()` helper escapes `$` before display |

## Student statement
I reviewed, tested, and can explain the code and technologies used in this application, including code developed with AI assistance. I am responsible for the correctness, functionality, and quality of the final submission.
