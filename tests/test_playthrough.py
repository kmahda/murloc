import subprocess

commands = """1
look around
walk around
search the area
collect bag
open the bag
inspect strange recipe
quests
help
search the area
walk around
search the area
go to sea
walk around
swim around
search the area
collect shell
collect stone
search the area
swim around
search the area
collect shell
collect stone
quests
open the bag
inspect strange recipe
swim around
search the area
collect shell
collect stone
swim around
search the area
collect shell
collect stone
swim around
search the area
collect shell
collect stone
open the bag
drop shell
go to
look around
go to bamboo forest
go to lagoon
help
build a house
go to bamboo forest
search the area
collect bamboo
open the bag
inspect strange recipe
walk around
search the area
collect bamboo
walk around
search the area
collect bamboo
walk around
search the area
collect bamboo
walk around
search the area
collect bamboo
walk around
search the area
collect bamboo
go to old camp
look around
go to old camp
search the area
collect rope
walk around
search the area
collect rope
look around
go to reed field
search the area
collect reed
walk around
search the area
collect reed
walk around
search the area
collect reed
walk around
search the area
collect reed
go to bamboo forest
look around
go to bamboo forest
go to lagoon
build a house
cool
2
"""


def test_player_can_win():
    result = subprocess.run(
        ["python3.14", "murloc.py"],
        check=False,
        input=commands,
        capture_output=True,
        text=True,
    )
    print(result.stdout)
    assert result.returncode == 0
    assert "The End." in result.stdout
    assert "Type anything to go back to menu: " in result.stdout
    assert result.stdout.count("== M E N U ==") == 2
