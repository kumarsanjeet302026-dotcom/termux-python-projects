print("Tumhare saare notes:\n")

with open("notes.txt", "r") as f:
    for line in f:
        print(line.strip())

