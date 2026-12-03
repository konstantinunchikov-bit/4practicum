with open("input1.txt", "r", encoding="utf-8") as infile:
    text = infile.read()

with open("output1.txt", "w", encoding="utf-8") as outfile:
    outfile.write(text.upper())
