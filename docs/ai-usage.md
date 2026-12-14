# AI Usage Report

Fill this in WHILE working. One entry per use.

| Who | Tool | Prompt (short) | What AI gave | What we checked or fixed |
|-----|------|----------------|--------------|--------------------------|
| Gülay | Gemini | Implement JSON storage (`storage.py`), group/expense validation (`group.py`), and unit tests | Generated `load_data`, `save_data`, `add_person`, `add_expense` functions and 5 `unittest` test cases | Reviewed validation rules, ran `unittest` locally (all 5 tests passed), and verified Git PR workflow |

| Hilala | Gemini | Balance calculation, debt settlement, and unit tests | Balance calculation and debt settlement functions plus unit tests | Reviewed the code, checked key names (`payer`), and ran unit tests |
 
 | Rübabə | Claude | Plan the project, write the requirements document, create the skeleton and `main.py`, and guide Git/GitHub step by step | Requirements document with user stories, project skeleton with a function contract, console menu `main.py`, Git instructions | Ran all tests and the Ali/Vüsal/Leyla example. Found that the AI-written PR description did not match the actual files and asked for a fix. Adapted `main.py` to Hilalə's `balance.py` names. Found that "ali" and "Ali" are accepted as two different people |