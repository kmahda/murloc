import general_actions


def test_collect_full_hands():
    current_state = {
        "does_murloc_wear_a_bag": False,
        "bag": {"stone": 2, "shell": 2},
        "bag_limit": 4,
        "items_in_the_bag": 4,
        "found_items": ["reed", "stone"],
    }
    general_actions.collect(current_state, "stone")
    assert current_state["items_in_the_bag"] == 4
    assert current_state["bag"] == {"stone": 2, "shell": 2}
    assert current_state["found_items"] == ["reed", "stone"]
