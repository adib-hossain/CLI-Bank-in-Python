import authentication
import printStat
import user_page
import profies
import capital

# ---------------Variables----------------
# Booleans----------
continue_to_mainloop = True
is_a_valid_user = False
# Numbers-----------
# Strings-----------


# -------------Start Of Program------------
printStat.welcome()
printStat.press_to_continue()

while continue_to_mainloop:
    is_a_valid_user = authentication.authenticate()
    if is_a_valid_user == False:
        break
    while is_a_valid_user == True:
        show_and_do_in_menu = printStat.menu()
        match show_and_do_in_menu:
            case "1":
                user_page.user_page()
            case "2":
                profies.main_menu()
            case "3":
                capital.loan_page()
