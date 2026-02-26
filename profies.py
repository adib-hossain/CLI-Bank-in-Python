import printStat

# -------------------------Variables----------------------------------
num_of_accs = 1201
num_of_empls = 23
# -------------------------fucntions----------------------------------


def add_profile():
    pass


def remove_profile():
    pass


def show_profile_all():
    for profile in Client_base_of_profiles:
        printStat.line()
        print(f"Account Holder Name : {profile.name}")
        print(f"ID no. : {profile.ID_no}")
        print(f"Total Capital : {profile.capital}")
        print(f"Total Loan : {profile.loan}")
        print(f"Contact info : {profile.Phone_number}")
        printStat.line()


def search_profile_by_ID_no(ID_no):
    pass


def search_profile():
    pass


def main_menu():
    printStat.line()
    print(f"1.List All profiles\n2.Add Profile\n3.Remove profile\n4.Seach Profile")
    printStat.line()
    command = input("choose your command : ").strip()
    match command:
        case "1":
            show_profile_all()
        case "2":
            add_profile()
        case "3":
            remove_profile()
        case "4":
            search_profile()

# -------------------------Classes------------------------------------


class client_profile:
    # ---------------attributes-------------
    name = ""
    ID_no: int
    Phone_number = ""
    capital = 0
    loan = 0
    # -------------------------------------

    # -------------methods-----------------
    def __init__(self, Name: str, starting_amount: int, phone_no: str, loan=0):
        self.name = Name
        self.Phone_number = phone_no.strip()
        self.capital += starting_amount
        self.loan += loan
        self.ID_no = ("2026-1-" + str(num_of_accs))

    def add_capital(self, amount=0):
        self.capital += amount
        search_profile_by_ID_no(self.ID_no)


# -------------------------Objects------------------------------------
# test purpose Obj
adib = client_profile("Adib Hossain", 10000, "01783-943958", 0)
Client_base_of_profiles = [adib]
