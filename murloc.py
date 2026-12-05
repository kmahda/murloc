import string
import subprocess

try:

    def main():
        subprocess.run("clear", check=False)
        title()
        choice = players_choice(the_menu())
        if choice == "1":
            level_1()
        elif choice == "2":
            quit_game()

    def title():
        print()
        print("    <murloc ascii art>      \n")
        print("     === MURLOC ===      \n")

    def the_menu():
        menu_options = {"start level 1": "1", "quit": "2"}
        print("      == M E N U ==   \n")
        for option, value in menu_options.items():
            print(f"{value}) {option}".title())
        print()
        return menu_options

    def players_choice(menu_options: dict):
        while True:
            choice = (
                input("~> ")
                .strip()
                .lower()
                .translate(str.maketrans("", "", string.punctuation))
            )
            if choice not in menu_options and choice not in menu_options.values():
                print()
                print(
                    f"MrGlMrGl: MrAhMrGl ArGL.... GlAhrGlMr. <'\"{choice}\" is something strange... Choose an option from the menu please'>\n"
                )
                continue
            if choice in menu_options:
                return menu_options[choice]
            return choice

    def level_1():
        subprocess.run("clear", check=False)
        level_1_story()
        current_location = "lagoon"
        while True:
            choice = (
                input("~> ")
                .lower()
                .strip()
                .translate(str.maketrans("", "", string.punctuation))
            )
            answer = get_options(choice)
            if answer == None:
                continue
            if answer == look_around:
                what_murloc_sees = look_around(current_location)
                continue
            if answer == go_to:
                try:
                    new_current_location = go_to(what_murloc_sees, current_location)
                except UnboundLocalError:
                    print("MrGlMrgl don't see any new places to go.")
                    continue
                if new_current_location == "stay here":
                    print(f"MrGlMrGL is staying in '{current_location.title()}'.")
                    continue
                current_location = new_current_location
                print()
                print(f"MrGlMrgl is in the '{current_location.title()}' now.\n")
                del what_murloc_sees
                continue
            if callable(answer):
                result = answer()
            print(answer)
            continue
            if result == "quit":
                break

    def level_1_story():
        print(
            """
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
        A wave throws a small murloc onto
        the warm sand of a quiet lagoon.
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    """
        )
        print("   MrGlMrGl: MrgGlArh? <'Where am I?'>\n")

    def get_options(choice):
        actions = {
            "look around": look_around,
            "go to": go_to,
            "help": print_help,
            "quit": quit_game,
        }
        hidden_actions = {"dance": dance, "tell a joke": joke}
        if choice == "help":
            return print_help(actions)
        if choice in actions:
            return actions[choice]
        elif choice in hidden_actions:
            return hidden_actions[choice]
        return "MrGlMrGl thinks: he can ask for help, or swim away (quit)."

    def print_help(actions: dict):
        the_help = ""
        print()
        print("MrGlMrGl: GlArMrMr... <'What can I do...'>:\n")
        for key in actions:
            the_help += "- "
            the_help += f"{key}\n".capitalize()
        print(the_help)

    def look_around(current_location):
        what_murloc_sees = check_locations(current_location)
        if "lagoon" in what_murloc_sees:
            print("I see a lagoon.")
        if "bamboo forest" in what_murloc_sees:
            print()
            print("MrGlMrGl sees bamboo forest nearby.\n")
            print(
                "MrGlMrGl: MrGl ArhMrgl Arh... <'A walk around in the forest never hurts...'>\n"
            )
        if "sea" in what_murloc_sees:
            print()
            print("MrGlMrGl sees a beautiful sea.\n")
            print("MrGlMrGl: GlMrArh AglrA... <'I think, I can swim there...'>\n")
        if "old camp" in what_murloc_sees and current_location == "lagoon":
            print()
            print(
                "MrGlMrGl sees strange buildings on the top of the cliff, but there is no visible path to that place.\n"
            )
            print(
                "MrGlMrGl: MrGlAr? MrGlah MrGlGl... <'What is that place? I don't see how I can get there...'>\n"
            )
        elif "old camp" in what_murloc_sees and current_location != "lagoon":
            print()
            print("I see the old camp.\n")
        if "reed field" in what_murloc_sees:
            print()
            print("I see the reed field\n")

        return what_murloc_sees

    def check_locations(current_location):
        locations = ("lagoon", "bamboo forest", "sea", "reed field", "old camp")
        # hidden_location = ["strange cave in the sea"]
        if current_location == "lagoon":
            return (locations[1], locations[2], locations[4])

    def go_to(what_murloc_sees, current_location):
        print()
        print("Go to:")
        for location in what_murloc_sees:
            print(f"- '{location.title()}'")
        print("- Stay here.\n")
        while True:
            location_choice = (
                input("~> ")
                .lower()
                .strip()
                .translate(str.maketrans("", "", string.punctuation))
            )
            if location_choice == "stay here":
                return "stay here"
            if location_choice not in what_murloc_sees:
                print(f"MrGlMrGl: MrGlArh! <'I cannot go to \"{location_choice}\"!'>")
                continue
            new_current_location = location_choice
            break

        return new_current_location

    def dance():
        print()
        print("MrGlMrGl wiggles his fins. Nothing happens.\n")

    def joke():
        print()
        print("Telling a joke. Ha-ha-ha\n")

    def quit_game():
        print()
        print("MrGlMrGl: MrgArh! <'Bye!'>\n")
        return "quit"

    main()
except KeyboardInterrupt:
    print()
    quit_game()
