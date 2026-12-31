import level1


def test_build_a_house_success():
    current_state = {
        "house_quest_received": True,
        "current_location": "lagoon",
        "unlocked_actions": [
            "look around",
            "help",
            "quit",
            "open the bag",
            "drop",
            "inspect",
        ],
        "known_actions": [
            "look around",
            "help",
            "quit",
            "open the bag",
            "drop",
            "inspect",
        ],
        "game_running": True,
        "does_murloc_wear_a_bag": True,
        "bag": {"bamboo": 6, "reed": 4, "stone": 5, "rope": 2, "shell": 4},
    }
    level1.build_a_house(current_state, None)
    assert not current_state["game_running"]
    assert "drop" not in current_state["unlocked_actions"]
    assert "inspect" not in current_state["unlocked_actions"]


def test_build_a_house_failed():
    current_state = {
        "house_quest_received": True,
        "current_location": "lagoon",
        "unlocked_actions": [
            "look around",
            "help",
            "quit",
            "open the bag",
            "drop",
            "inspect",
        ],
        "known_actions": [
            "look around",
            "help",
            "quit",
            "open the bag",
            "drop",
            "inspect",
        ],
        "game_running": True,
        "does_murloc_wear_a_bag": True,
        "bag": {"bamboo": 4, "reed": 2, "stone": 5, "rope": 2, "shell": 4},
    }
    level1.build_a_house(current_state, None)
    assert current_state["game_running"]
    assert "drop" not in current_state["unlocked_actions"]
    assert "inspect" not in current_state["unlocked_actions"]
