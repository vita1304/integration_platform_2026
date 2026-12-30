# Крок 1: Залежності

## 1. Додавання `pytest-cov`

Команда: `uv add --dev pytest-cov`

### Що змінилося в `pyproject.toml`

Додався лише один рядок із пакетом в групу `dev` який я явно вказав.

```diff
dev = [
     "pre-commit>=4.7.0",
     "pytest>=9.2.0",
+    "pytest-cov>=7.1.0",
     "ruff>=0.17.6",
 ]
```
## 2.  Що змінилось в uv.lock
128 insertions(+), 1 deletion(-)


## 3. Командою uv tree встановились транзитивні залежності:
```
pytest-cov v7.1.0 (group: dev)
│   ├── coverage v7.18.1
│   ├── pluggy v1.7.0
│   └── pytest v9.2.0 (*)
```
* Після uv remove --dev pytest-cov команда git status не показала змін у pyproject.toml та uv.lock.
* Після видалення теки .venv (Remove-Item -Recurse -Force .venv) команда uv sync заново відновила середовище з uv.lock.
* uv run pytest: 161 passed in 4.86s

## 4. Чому uv lock кладемо в Git а venv ні
* .venv це купа бібліотек, при чому привязаних до конкретної операційної системи, тому не кладуть. А ось uv.lock це маленький текстовий файлик де вказані точні версії прямих та транзитивних пакетів.
