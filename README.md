# Password Strength Checker (Web Report)

A beginner cybersecurity tool built with Python and HTML. It checks password length, numbers, uppercase letters, and symbols in Python, then generates a styled HTML report in your browser.

## How It Works
1. `checker.py` asks for a test password in the terminal and calculates a strength score (`Weak`, `Okay`, or `Strong`).
2. It reads `template.html` and replaces the `{{LENGTH}}`, `{{RATING}}`, and `{{COLOR}}` placeholders with the results.
3. It saves `result.html` and automatically opens it in your web browser.

## How to Run
Make sure `checker.py` and `template.html` are in the same folder, then run:

```bash
python3 checker.py
```

*(Note: This is a learning project, do not enter real passwords.)*
*(If you are running this inside GitHub Codespaces, open `result.html` manually or run `python3 -m http.server 8000` to view it in your browser.)*
