import webbrowser

password = input("Enter a test password (do not use a real one): ")

has_number = False
has_upper = False
has_symbol = False

for char in password:
    if char.isdigit():
        has_number = True
    if char.isupper():
        has_upper = True
    if not char.isalnum():
        has_symbol = True

score = 0
if len(password) >= 12:
    score += 1
if has_number:
    score += 1
if has_upper:
    score += 1
if has_symbol:
    score += 1

if score <= 2:
    rating = "Weak"
    color = "red"
elif score == 3:
    rating = "Okay"
    color = "orange"
else:
    rating = "Strong"
    color = "green"

with open("template.html", "r", encoding="utf-8") as file:
    html = file.read()

html = html.replace("{{LENGTH}}", str(len(password)))
html = html.replace("{{RATING}}", rating)
html = html.replace("{{COLOR}}", color)

with open("result.html", "w", encoding="utf-8") as file:
    file.write(html)

webbrowser.open("result.html")
