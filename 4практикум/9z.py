import os

with open("input9.txt", "r") as infile:
    lines = infile.readlines()

os.makedirs("simple", exist_ok=True)

with open(os.path.join("simple", "output9.txt"), "w") as outfile:
    for line in lines[1::2]:
        outfile.write(line)
