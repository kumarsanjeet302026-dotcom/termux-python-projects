u = input("Username: ")
p = input("Password: ")

found = False

with open("users.txt", "r") as f:
    for line in f:
        username, password = line.strip().split(",")
        if u == username and p == password:
            found = True
            break

if found:
    print("Login Successful ✅")
else:
    print("Wrong Username or Password ❌")
