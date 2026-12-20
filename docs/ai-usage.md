# AI Usage Report

Fill this in WHILE working. One entry per use.

| Who | Tool | Prompt (short) | What AI gave | What we checked or fixed |
|-----|------|----------------|--------------|--------------------------|
| Gülay | Gemini | Implement JSON storage (`storage.py`), group/expense validation (`group.py`), and unit tests | Generated `load_data`, `save_data`, `add_person`, `add_expense` functions and 5 `unittest` test cases | Reviewed validation rules, ran `unittest` locally (all 5 tests passed), and verified Git PR workflow |
| Hilala | Gemini | Balance calculation, debt settlement, and unit tests | Balance calculation and debt settlement functions plus unit tests | Reviewed the code, checked key names (`payer`), and ran unit tests |
| Hilalə Kərimli | Gemini | Update requirements.md for Flask web app (FR11-FR16, US7-US10) and add balance unit tests | Drafted FR11-FR16, US7-US10, and 4 additional unit tests for `tests/test_balance.py` | Moved FR11-FR16 into table and US7-US10 after US6, removed syntax error (`0 - 30 == -30.0`), ran `python -m unittest discover tests` (13 tests OK) |