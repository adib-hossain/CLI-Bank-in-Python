import hashlib
import getpass


def ask_for_username() -> str:
    return input("Input Your Username : ").strip().lower()


def ask_for_password():
    return getpass.getpass().strip()


def authenticate():
    Max_attempts = 3
    attempts = 0

    while attempts <= Max_attempts:
        user_name = ask_for_username()
        user_password = ask_for_password()
        hashed_password = hash_password(user_password)

        if user_name in user_book and hashed_password in user_book[user_name]:
            print(f"Log in successful.Access Granted")
            print(f"Hello {user_name} , Welcome to Russian Bank API!!")
            return True
        else:
            attempts += 1
            print(
                f"Invalid Credentials.\nAttempts left : {Max_attempts - attempts}")

    print("Account Locked.Too many failed attempts!")
    return False


def hash_password(input_password: str):
    return hashlib.sha3_256(input_password.encode()).hexdigest()


# -----------------Database-------------------------
user_book = {
    "adib": hash_password("1234"),
    "admin": hash_password("4321")
}
# ----------------------------------------------------
