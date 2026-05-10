username = input("Username banao: ")
password = input("Password banao: ")

with open("users.txt", "a") as f:
    f.write(username + "," + password + "\n")

print("User register ho gaya ✅")


