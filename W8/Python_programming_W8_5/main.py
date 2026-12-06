import hashlib


CREDENTIALS_FILE = "credentials.txt"
SEPARATOR = ";"


def hash_password(password: str) -> str:
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def load_credentials() -> list[dict]:
    users = []

    try:
        with open(CREDENTIALS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                fields = line.split(SEPARATOR)
                if len(fields) == 3:
                    users.append({
                        "user_id": fields[0],
                        "username": fields[1],
                        "password_hash": fields[2]
                    })

    except FileNotFoundError:
        pass

    return users


def register_user():
    username = input("Insert username: ")
    password = input("Insert password: ")

    users = load_credentials()
    user_ids = [int(user["user_id"]) for user in users if user["user_id"].isdigit()]

    if user_ids:
        new_user_id = max(user_ids) + 1
    else:
        new_user_id = 0

    password_hash = hash_password(password)

    with open(CREDENTIALS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{new_user_id}{SEPARATOR}{username}{SEPARATOR}{password_hash}\n")

    print("User registration completed!")


def login_user():
    username = input("Insert username: ")
    password = input("Insert password: ")

    password_hash = hash_password(password)
    users = load_credentials()

    for user in users:
        if user["username"] == username and user["password_hash"] == password_hash:
            print("Login successful!")
            user_menu(user)
            return

    print("Invalid username or password.")


def user_menu(user: dict):
    while True:
        print("\nUser options:")
        print("1 - View profile")
        print("2 - Change password")
        print("3 - Logout")

        choice = input("Your choice: ")

        if choice == "1":
            print("User profile:")
            print(f"User ID: {user['user_id']}")
            print(f"Username: {user['username']}")

        elif choice == "2":
            print("Password change is not implemented.")

        elif choice == "3":
            print("Logging out.")
            break

        else:
            print("Invalid choice. Please try again.")


def main():
    print("Program starting.")

    while True:
        print("\nOptions:")
        print("1 - Login")
        print("2 - Register")
        print("0 - Exit")

        choice = input("Your choice: ")

        if choice == "1":
            login_user()

        elif choice == "2":
            register_user()

        elif choice in ("0", "3"):
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please try again.")

    print("\nProgram ending.")


if __name__ == "__main__":
    main()
