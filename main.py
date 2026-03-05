with open("input.txt", "r") as f:
    text = f.read()
print(text)

for semn in ".,!?;:":
    text = text.replace(semn, "")
print(text)

text = text.lower()
print(text)

while "  " in text:
    text = text.replace("  ", " ")
print(text)