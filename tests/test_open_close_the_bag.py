import general_actions


def test_open_the_bag():
    current_state = {
        "unlocked_actions": ["look around", "help", "quit", "open the bag"],
        "known_actions": ["look around", "help", "quit", "open the bag"],
        "does_murloc_wear_a_bag": True,
        "bag": {"shell": 4, "stone": 1, "reed": 1, "rope": 1},
    }
    general_actions.open_the_bag(current_state, None)
    assert "drop" in current_state["unlocked_actions"]
    assert "inspect" in current_state["unlocked_actions"]


def test_close_the_bag_if_opened():
    current_state = {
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
        "does_murloc_wear_a_bag": True,
        "bag": {"shell": 4, "stone": 1, "reed": 1, "rope": 1},
    }
    assert general_actions.close_the_bag(current_state)
    assert "drop" not in current_state["unlocked_actions"]
    assert "inspect" not in current_state["unlocked_actions"]


def test_close_the_bag_if_closed():
    current_state = {
        "unlocked_actions": [
            "look around",
            "help",
            "quit",
            "open the bag",
        ],
        "known_actions": [
            "look around",
            "help",
            "quit",
            "open the bag",
        ],
        "does_murloc_wear_a_bag": True,
        "bag": {"shell": 4, "stone": 1, "reed": 1, "rope": 1},
    }
    assert not general_actions.close_the_bag(current_state)
