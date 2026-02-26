def line(num: int = 40):
    line = "-"
    for i in range(num):
        line = line + "-"
    print(line)


def welcome():
    line()
    print("Wecome to the State Bank of Russia")
    line()


def press_to_continue():
    input("\nPress Enter to Continue\n")


def menu():
    line()
    print("Choose one from below:")
    print("1.Add User\n2.Manage Profiles\n3.Manage overall loans")
    command = input("\nChoose your command : ")
    line()
    return command
