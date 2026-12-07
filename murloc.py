import string
import subprocess



def main():
    try:
        subprocess.run("clear", check=False)
        title()
        choice = players_choice(the_menu())
        if choice == "1":
            level_1()
        elif choice == "2":
            quit_game()
    except KeyboardInterrupt, EOFError:
        print()
        quit_game()



def title():
    print("\n    <murloc ascii art>      \n")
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
            print(
                f"\nMrGlMrGl: MrAhMrGl ArGL.... GlAhrGlMr. <'\"{choice}\" is something strange... Choose an option from the menu please'>\n"
            )
            continue
        if choice in menu_options:
            return menu_options[choice]
        return choice

def level_1():
    subprocess.run("clear", check=False)
    level_1_story()
    current_state = {
        "current_location": "lagoon",
        "looked_around_at": [],
        "visited_locations": ["lagoon"],
        "what_murloc_sees": [],
        "where_murloc_can_go": [],
        "unlocked_actions": ["look around", "help", "quit"],
        "bag": "Empty",
        "storage": "Empty",
        "game_running": True,
    }
    while current_state["game_running"]:
        choice = (
            input("~> ")
            .lower()
            .strip()
            .translate(str.maketrans("", "", string.punctuation))
        )
        answer = get_options(choice, current_state)
        if callable(answer):
            answer(current_state)
        elif isinstance(answer, str):
            print(answer)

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

def get_options(choice, current_state):
    actions = {
        "look around": look_around,
        "go to": go_to,
        "help": print_help,
        "quit": quit_game,
    }
    hidden_actions = {"dance": dance, "joke": joke, "where am i": where_am_i}
    if choice == "help":
        return print_help(actions, current_state)
    if choice in actions and choice in current_state["unlocked_actions"]:
        return actions[choice]
    elif choice in hidden_actions:
        return hidden_actions[choice]
    return "\nMrGlMrGl thinks: he can ask for help, or swim away (quit).\n"

def print_help(actions: dict, current_state):
    the_help = ""
    print("\nMrGlMrGl: GlArMrMr... <'What can I do...'>:\n")
    for key in actions:
        if key not in current_state["unlocked_actions"]:
            continue
        the_help += "- "
        the_help += f"{key}\n".capitalize()
    print(the_help)

def look_around(current_state):
    check_locations(current_state)
    if "lagoon" in current_state["what_murloc_sees"]:
        print("\nI see a Lagoon.\n")
    if "bamboo forest" in current_state["what_murloc_sees"]:
        print("\nI see the Bamboo Forest nearby.")
    if "sea" in current_state["what_murloc_sees"]:
        print("\nI see the Sea.")
    if (
        "old camp" in current_state["what_murloc_sees"]
        and current_state["current_location"] == "lagoon"
    ):
        print("\nI see an Old Camp from Lagoon. Do not see the path.")
    elif (
        "old camp" in current_state["what_murloc_sees"]
        and current_state["current_location"] != "lagoon"
    ):
        print("\nI see the old camp.")
    if "reed field" in current_state["what_murloc_sees"]:
        print("\nI see the reed field.")
    if current_state["current_location"] not in current_state["looked_around_at"]:
        current_state["looked_around_at"].append(current_state["current_location"])
    if "go to" not in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].append("go to")
        print("\nNew actions are available!")
    print()

def check_locations(current_state):
    world_map = {
        "sea": ["lagoon"],
        "lagoon": ["sea", "bamboo forest"],
        "bamboo forest": ["lagoon", "old camp", "reed field"],
        "old camp": ["bamboo forest", "reed field"],
        "reed field": ["old camp", "bamboo forest"],
    }
    what_can_be_seen = {
        "sea": ["lagoon", "bamboo forest"],
        "lagoon": ["sea", "bamboo forest", "old camp"],
        "bamboo forest": ["old camp", "reed field"],
        "old camp": ["bamboo forest", "reed field", "lagoon", "sea"],
        "reed field": ["old camp", "bamboo forest"],
    }
    current_state["what_murloc_sees"] = what_can_be_seen[
        current_state["current_location"]
    ]
    current_state["where_murloc_can_go"] = world_map[
        current_state["current_location"]
    ]

def go_to(current_state):
    print("\nGo to:")
    for location in current_state["where_murloc_can_go"]:
        print(f"- {location.title()}")
    print(f"- Stay in {current_state['current_location'].title()} [Stay]\n")
    while True:
        location_choice = (
            input("~> ")
            .lower()
            .strip()
            .translate(str.maketrans("", "", string.punctuation))
        )
        if location_choice == "stay":
            print(f"\nStaying in {current_state['current_location'].title()}.\n")
            return
        if location_choice not in current_state["where_murloc_can_go"]:
            print(f"MrGlMrGl: MrGlArh! <'I cannot go to \"{location_choice}\"!'>\n")
            continue
        break

    have_murloc_been_here(current_state, location_choice)

    print(f"\nI'm in {current_state['current_location']} now.\n")

def have_murloc_been_here(current_state, location_choice):
    if location_choice in current_state["visited_locations"]:
        if location_choice in current_state["looked_around_at"]:
            current_state["current_location"] = location_choice
            check_locations(current_state)
            return
        current_state["what_murloc_sees"] = []
        current_state["where_murloc_can_go"] = [current_state["current_location"]]
        current_state["current_location"] = location_choice

    elif location_choice not in current_state["visited_locations"]:
        current_state["what_murloc_sees"] = []
        current_state["where_murloc_can_go"] = [current_state["current_location"]]
        current_state["visited_locations"].append(location_choice)
        current_state["current_location"] = location_choice

def where_am_i(current_state):
    print(f"\n{current_state['current_location']}\n")

def dance(current_state):
    print("\nMrGlMrGl wiggles his fins. Nothing happens.\n")

def joke(current_state):
    print("\nTelling a joke. Ha-ha-ha\n")

def quit_game(current_state=None):
    print("\nMrGlMrGl: MrgArh! <'Bye!'>\n")
    if current_state is not None:
        current_state["game_running"] = False

main()

