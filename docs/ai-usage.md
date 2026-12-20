# AI Usage Report

Fill this in WHILE working. One entry per use.

| Who | Tool | Prompt (short) | What AI gave | What we checked or fixed |
|-----|------|----------------|--------------|--------------------------|
| Gülay | Gemini | Implement JSON storage (`storage.py`), group/expense validation (`group.py`), and unit tests | Generated `load_data`, `save_data`, `add_person`, `add_expense` functions and 5 `unittest` test cases | Reviewed validation rules, ran `unittest` locally (all 5 tests passed), and verified Git PR workflow |
| Hilala | Gemini | Balance calculation, debt settlement, and unit tests | Balance calculation and debt settlement functions plus unit tests | Reviewed the code, checked key names (`payer`), and ran unit tests |
| Hilalə Kərimli | Gemini | Update requirements.md for Flask web app (FR11-FR16, US7-US10) and add balance unit tests | Drafted FR11-FR16, US7-US10, and 4 additional unit tests for `tests/test_balance.py` | Moved FR11-FR16 into table and US7-US10 after US6, removed syntax error (`0 - 30 == -30.0`), ran `python -m unittest discover tests` (13 tests OK) |

| Gülay | Gemini | Fix case-sensitivity bug in `add_person` (`src/group.py`), add unit tests, and explain `web.py` flow | Suggested comparing names with `.lower()` while preserving original casing, added `test_add_person_case_insensitive`, and explained line-by-line logic and `apply_change` flow | Restored `add_expense` after accidental overwrite, deleted temporary `.ipynb` file, ran `python -m unittest discover tests` (14 tests OK), and answered 5 review questions |

| Rübabə | Claude | Plan the project, write the requirements document, create the skeleton, `main.py` and the web interface (Flask API, page with EN/AZ, dark mode, charts), and guide Git/GitHub step by step | Requirements document, project skeleton with a function contract, console menu, Flask web app with tests, Git instructions | Ran all tests and the Ali/Vüsal/Leyla example in the console and in the browser. Found that the AI-written PR description did not match the actual files and asked for a fix. Adapted `main.py` to Hilalə's `balance.py` names. Found that "ali" and "Ali" were accepted as two different people (fixed by Gülay). Checked every button of the website by hand |