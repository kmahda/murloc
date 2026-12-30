def quests(current_state, argument):
    quest_descriptions = {
        "new home": "quest description",
    }
    quest_requirements = {
        "new home": {"bamboo": 6, "reed": 4, "stone": 5, "rope": 2, "shell": 4}
    }
    quest_completion = {
        "new home": False,
    }
    return quest_descriptions, quest_requirements, quest_completion


def can_murloc_build(current_state, argument):
    _quest_descriptions, quest_requirements, _quest_completion = quests(
        current_state, argument
    )
    item_count = 0
    for item_from_bag in current_state["bag"]:
        if item_from_bag in quest_requirements["new home"]:
            if (
                current_state["bag"][item_from_bag]
                > quest_requirements["new home"][item_from_bag]
            ):
                item_count += quest_requirements["new home"][item_from_bag]
                continue
            item_count += current_state["bag"][item_from_bag]
    return bool(
        current_state["current_location"] == "lagoon"
        and current_state["house_quest_received"]
        and item_count >= 7
    )


def can_murloc_finish_a_house(current_state, argument):
    _quest_descriptions, quest_requirements, _quest_completion = quests(
        current_state, argument
    )
    item_count = 0
    for item_from_bag in current_state["bag"]:
        if item_from_bag in quest_requirements["new home"]:
            if (
                current_state["bag"][item_from_bag]
                > quest_requirements["new home"][item_from_bag]
            ):
                item_count += quest_requirements["new home"][item_from_bag]
                continue
            item_count += current_state["bag"][item_from_bag]
    return item_count
