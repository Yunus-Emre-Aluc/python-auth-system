while True:
    print("\n1-Register\n2-Login\n3-Change Password\n4-Exit")
    choice=input("Enter your choice:")

    if choice=="1":
        username=input("Enter username:")
        password=input("Enter password:")

        if " " in password:
            print("Password cannot contain spaces...")
            continue
            
        missing=[]

        uppercase_count=0
        lowercase_count=0
        special_char_count=0
        digit_count=0
        score=0

        for char in password:
            if char.isupper():
                uppercase_count+=1
            elif char.islower():
                lowercase_count+=1
            elif char.isdigit():
                digit_count+=1
            elif not char.isalnum():
                special_char_count+=1

        if len(password)>=10:
            score+=1
        else:
            missing.append("Password must be at least 10 characters long")
        if uppercase_count>=3:
            score+=1
        else:
            missing.append("Password must contain at least 3 uppercase letters")
        if lowercase_count>=3:
            score+=1
        else:
            missing.append("Password must contain at least 3 lowercase letters")
        if digit_count>=3:
            score+=1
        else:
            missing.append("Password must contain at least 3 digits")
        if special_char_count>=1:
            score+=1
        else:
            missing.append("Password must contain at least 1 special character")

        for miss in missing:
            print(miss)

        if score<5:
            print("\nPlease fix the missing requirements and try again...\n")
            continue
    

        with open("users.txt", "a") as file:
            file.write(username+","+password+"\n")

        print("\nRegistration successful!\n")
    
    elif choice=="2":
        username=input("Enter username:")
        password=input("Enter password:")

        try:
            with open("users.txt", "r") as file:
                data=file.readlines()

            login_success=False

            for line in data:
                stored_username, stored_password=line.strip().split(",")

                if username==stored_username and password==stored_password:
                    login_success=True
                    break

            if login_success:
                print("\nLogin successful!\n")
            else:
                print("\nInvalid credentials!\n")

        except FileNotFoundError:
            print("\nNo registered users found...\n")
    
    elif choice=="3":
        username=input("Enter username:")
        old_password=input("Enter old password:")
        new_password=input("Enter new password:")

        if " " in new_password:
            print("Password cannot contain spaces...")
            continue
            
        missing=[]

        uppercase_count=0
        lowercase_count=0
        special_char_count=0
        digit_count=0
        score=0

        for char in new_password:
            if char.isupper():
                uppercase_count+=1
            elif char.islower():
                lowercase_count+=1
            elif char.isdigit():
                digit_count+=1
            elif not char.isalnum():
                special_char_count+=1

        if len(new_password)>=10:
            score+=1
        else:
            missing.append("Password must be at least 10 characters long")
        if uppercase_count>=3:
            score+=1
        else:
            missing.append("Password must contain at least 3 uppercase letters")
        if lowercase_count>=3:
            score+=1
        else:
            missing.append("Password must contain at least 3 lowercase letters")
        if digit_count>=3:
            score+=1
        else:
            missing.append("Password must contain at least 3 digits")
        if special_char_count>=1:
            score+=1
        else:
            missing.append("Password must contain at least 1 special character")

        for miss in missing:
            print(miss)

        if score<5:
            print("\nPlease fix the missing requirements and try again...\n")
            continue

        try:
            with open("users.txt","r") as file:
                data=file.readlines()
            
            updated_data=[]
            password_changed=False

            for line in data:
                stored_username, stored_password=line.strip().split(",")

                if username==stored_username and old_password==stored_password:
                    updated_data.append(username+","+new_password+"\n")
                    password_changed=True
                else:
                    updated_data.append(line)
            
            with open("users.txt","w") as file:
                file.writelines(updated_data)

            if password_changed:
                print("\nPassword changed successfully!\n")
            else:
                print("\nPassword change failed. Incorrect username or password.\n")
        
        except FileNotFoundError:
            print("No registered users found...")

    elif choice=="4":
        break
    else:
        print("Invalid choice...")