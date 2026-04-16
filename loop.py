while True:
    enter = input("Enter the password: ")
    if enter == "admin123":
        print("yes its the correct password")
        break
    else:
        print("incorrect password try again!")
        continue