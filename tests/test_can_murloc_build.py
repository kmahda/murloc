import murloc


def test_can_murloc_build_success():
    current_state = {
        "house_quest_received": True,
        "current_location": "lagoon",
        "bag": {"shell": 4, "stone": 1, "reed": 1, "rope": 1},
    }
    assert murloc.can_murloc_build(current_state, None)


def test_can_murloc_build_failed():
    current_state = {
        "house_quest_received": True,
        "current_location": "lagoon",
        "bag": {"shell": 1, "stone": 2, "bamboo": 1, "rope": 2},
    }
    assert not murloc.can_murloc_build(current_state, None)
