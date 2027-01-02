# Pre-commit хуки

## 1. Коміт, який зупинив `ruff format`
```text
(integration-platform) PS D:\MY_BIG_PROJECT\integration_platform_2026> git commit -m 'play with symbols'
trim trailing whitespace.................................................Passed
fix end of files.........................................................Failed
- hook id: end-of-file-fixer
- exit code: 1
- files were modified by this hook

Fixing notes/step-01/check_step1.py

check yaml...........................................(no files to check)Skipped
check toml...........................................(no files to check)Skipped
check for added large files..............................................Passed
detect private key.......................................................Passed
ruff check...............................................................Passed
ruff format..............................................................Failed
- hook id: ruff-format
- files were modified by this hook

1 file reformatted
```
## 2. Коміт, який зупинив локальний хук `no-print-in-src`
```text
(integration-platform) PS D:\MY_BIG_PROJECT\integration_platform_2026> git commit -m 'test hook in src'
trim trailing whitespace.................................................Passed
fix end of files.........................................................Failed
- hook id: end-of-file-fixer
- exit code: 1
- files were modified by this hook

Fixing src/integration_platform/tmp_debug.py

check yaml...............................................................Passed
check toml...........................................(no files to check)Skipped
check for added large files..............................................Passed
detect private key.......................................................Passed
ruff check...............................................................Passed
ruff format..............................................................Passed
No print() in src/.......................................................Failed
- hook id: no-print-in-src
- exit code: 1

src/integration_platform/tmp_debug.py:1:print("check_step1.py")
```
## 3. Чому хук, який виправив файл, усе одно скасовує коміт?
*Щоб розробник міг переглянути автоматичні зміни і бути свідомим щод них.

## 4. Як можна обійти хук
*Використати команду --no-verify, яка пропустить усі перевірки.
