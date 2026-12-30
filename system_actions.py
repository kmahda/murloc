import random


def quit_game(current_state=None, argument=None):
    print("\nMrGlMrGl: MrgArh! <'Bye!'>\n")
    if current_state is not None:
        current_state["game_running"] = False
    return "quit_the_game"


def print_help(current_state, argument):
    the_help = ""
    print("\nMrGlMrGl: GlArMrMr... <'What can I do...'>:\n")
    for key in current_state["actions"]:
        if key not in current_state["unlocked_actions"]:
            continue
        if key == "go to":
            the_help += f"- {key.capitalize()} <location>\n"
            continue
        elif key == "drop" or key == "inspect":
            if not current_state["does_murloc_wear_a_bag"]:
                the_help += f"- {key.capitalize()} <item in hands>\n"
                continue
            the_help += f"- {key.capitalize()} <item from the bag>\n"
            continue
        elif key == "collect":
            the_help += f"- {key.capitalize()} <item>\n"
            continue
        elif (
            current_state["current_location"] == "sea"
            and key == "walk around"
            or current_state["current_location"] != "sea"
            and key == "swim around"
        ):
            continue
        the_help += f"- {key.capitalize()}\n"
    print(the_help)


def wrong_input_reply():
    messages = [
        "Wrong input message 1",
        "Wrong input message 2",
        "Wrong input message 3",
        "Wrong input message 4",
        "Wrong input message 5",
        "Wrong input message 6",
    ]
    return random.choice(messages)


def unknown_command(current_state, argument):
    print(f"\n{wrong_input_reply()}\n")
