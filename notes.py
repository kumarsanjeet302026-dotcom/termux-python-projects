note = input("Apna note likho: ")

with open("notes.txt", "a") as f:
    f.write(note + "\n")

print("Note save ho gaya ✅")
