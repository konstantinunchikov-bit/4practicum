with open("input2.txt", "r") as infile:
    lines = infile.readlines()

with open("output2.txt", "w") as outfile:
    for line in lines:
        if line.lower().startswith("a"):
            outfile.write(line)
