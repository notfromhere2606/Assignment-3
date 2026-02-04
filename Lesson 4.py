correct_user = "python"
correct_pass = "rules"
tries = 0

while tries < 5:
    username = input("Username: ")
    password = input("Password: ")

    if username == correct_user and password == correct_pass:
        print("Welcome")
        break
    
    tries += 1
    
    if tries == 5:
        print("Access denied")
    else:
        print(f"Incorrect. You have {5 - tries} attempts left.")