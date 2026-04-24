try:
    username = input("Enter username: ")
    age = int(input("Enter age: "))

    with open("users.txt", "a") as file:
        file.write(f"{username} - {age}\n")

    print("\nSaved Users:")
    with open("users.txt", "r") as file:
        print(file.read())

except ValueError:
    print("Error: Age must be a number.")

except Exception as e:
    print("An unexpected error occurred:", e)

finally:
    print("System complete.")