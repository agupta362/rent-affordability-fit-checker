# Deliverable 3 Checklist (60 points)

**Due:** Tuesday, December 8, 2026 (exam period 11:30 am – 2:30 pm)  
**GitHub:** https://github.com/agupta362/rent-affordability-fit-checker  
**Live app:** https://rent-affordability-fit-checker-ahfxacqsajomfrdavavn4w.streamlit.app/

## Submission items

| # | Requirement | Where | Done |
|---|---|---|---|
| 1 | GitHub link, fully developed repo, README | This repo · [`README.md`](../README.md) | Yes |
| 1a | Link to completed app / screenshots / install instructions | README top + §6, §10, §11 | Yes |
| 1b | Testing evidence and documentation | [`TESTING.md`](TESTING.md), [`test_results.txt`](test_results.txt), `tests/` (14 tests) | Yes |
| 1c | AI use statement | README §8 + [`AI_USE_STATEMENT.md`](AI_USE_STATEMENT.md) | Yes |
| 1d | Presentation using the course template | [`CIS3400_Final_Showcase_Gupta.pptx`](CIS3400_Final_Showcase_Gupta.pptx) | Yes |

## README requirements

| Requirement | README section | Done |
|---|---|---|
| Project description, intended users, key features | §1, §2 | Yes |
| Architecture / pipeline diagram | §4 (`docs/architecture.png`) | Yes |
| Technologies, libraries, services | §3 | Yes |
| Installation and execution instructions | §6 | Yes |
| Testing evidence incl. at least one error / edge case | §7 (income $0 screenshot + table) | Yes |
| AI use disclosure | §8 | Yes |
| Clickable link to the deployed app | Top + §11 | Yes |
| Screenshots of the running app | §10 (4 screenshots) + §7 edge case | Yes |

## Presentation expectations → slide

| Expectation | Slide |
|---|---|
| Problem and who will use it | 2 — Problem & Solution |
| Complete pipeline and how components work together | 3 — Architecture & Pipeline |
| Demonstrate the working app | 4 — Live demo (switch to browser) |
| Explain a meaningful section of Python code | 5 — `RentFitPredictor.predict()` |
| How generative AI was used | 6 — AI-assisted development |
| A technical challenge, the fix, and what I learned | 6 — feature-order challenge + lessons |
| Answer questions | 7 — Questions; answers prepared in [`PRESENTATION_SCRIPT.md`](PRESENTATION_SCRIPT.md) |

## Bring to the exam
1. Laptop with the repo cloned and `pip install -r requirements.txt` done
2. Open the live app 5 minutes early (Streamlit Cloud apps sleep when idle and take ~30 s to wake)
3. Backup: `streamlit run app.py` locally if Wi-Fi fails
4. PPTX open in Presenter View (speaker notes contain the script)
5. GitHub link + live app link ready to submit
