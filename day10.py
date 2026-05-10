name = input("Apna naam likho: ")

file = open("data.txt", "a")
file.write(name + "\n")
file.close()

print("Data file me save ho gaya ✅")

