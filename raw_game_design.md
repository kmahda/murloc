The lore itself I'll write later or if you will tell me to do now, I'll do now.

A muloc will have default parameters, which will allow him to do some actions successfully or not. Parameters from DnD:
Strength; Dexterity; Constitution; Intelligence; Wisdom; Charisma.
The pull of actions will be different in different areas. Actions could be following:
1) Look around -> describing what you see. This will check for new location paths. Because by default you don’t know where to go. This action might fail if the user will get a bad dice score. The message will appear on the screen, e.g. “When you screw up eyes to look around the wind blow and a small dust got into your eye. It feels terrible. You don’t see anything.
2) Go to the “location” -> describing a process of moving to a new location. In the result, you’ll get to this place. The player will be able to change location from furthers to required, but this will take time of describing this location changes. For example, “You walking through a reed field and you saw a fox which tried to catch a rabbit. Finally, You left a field and reached a bamboo forest. The unwalkable route you’ve chosen, but you managed to get to laguna.” I really described it in not interesting way, but it’s an idea not a finale version.
3) Search for an item. -> describing the search process. It could also fail with an appropriate message like in “Look around”. I won’t create a message for each action yet, we’ll do it later.
4) Walk around the area -> I think, this action or maybe something similar should be added to prevent user to spam similar action again and again. What I mean is before another “search for item” a user should walk around to find a better item, or a batter place.
5) Collect an item -> collecting an item. The first item which user should find in a first location is a small bag, which some traveler had lost. Otherwise, the user won’t be able to carry much. Generally, they won’t be able to carry much anyway, but without a bag even less. They will have to move all required items back to lagune and store them there.
6) Check the bag -> checking what is inside the bag and how much space left. The won’t be exact information how much space left for the user. Only a message like: “The bag is empty.” “The bag is almost full”. “The bag is full and heavy”. And maybe some other messages.
7) Thow the item away (maybe you can suggest better naming) -> get rid of the item. It removes it with a message on the screen
8) Store the items -> place items close to the place where the house will be placed.
9) Build a house -> try to build a house. Impossible to finish without all components. A try in case of lack of components can lead to destroying some components. Without instruments the chance is lower than average. At least 2 tries will require to build without instruments
10) check a quest -> show the quest the player is on and requirement which are fulfilled and not yet fulfilled. 
11) check the map -> check the revealed points of map. The reveled points will be added once they are seen. I would love to drow it somehow using ascii if it is possible and reveal like a fog of war
12) Save the game -> saving a game at this point
13) Quit -> quit the game and save before. Kernel signals should be handled as well. E.g. ctl+c, should make a save before the exit, or even better ask user, whether they want exit the game?
14) go back to menu -> go back to level selection and save before that. Also, I think, actions 12, 13 and 14 should not be present all the time. They should leave in other button, like “system actions”


Maybe later I’ll come up with some other actions, or you will suggest something to add or change.
The player will play as murloc with a name MrGlMrGl. They will start in a very beautiful and peaceful laguna, which MrGlMrGl have chosen to be place for living.

The first location: MrGlMrGl’s laguna. Here he will build a home and leave.
The second location: sea nearby. There you can find some stones and shells. Shells should have higher chance of drop then stones. Also, I can find with a good luck, some treasure (don’t know what yet. Will come up later)
The third location: bamboo forest nearby. The you can find bamboo sticks. You need appropriate size of stick. The player could try to gather a bamboo stick which is still in the ground and on the floor broken, but the chance is low, because it is a bamboo tree and the murloc is quite weak and don’t have an instrument for that, like saw or axe or knife. Also, they can find stones here, with a bit hire chance than in the sea.
The fourth location: reed field close to the forest. You can’t find this location from laguna or sea area. There you can find reed and stones (with a low chance).
The fifth location: old human camp. Here you can find rope and instruments for building with a low chance. Without these instruments, you will get lower chance to build a house from the first try. With extremely low chance you could find a picture (recipe) of a fishing rod. You can find this place from the laguna with very low chance, but you won’t be able to get there from laguna and you won’t know how. You can also find this place from bamboo forest.

You can complete this level and finish the game at this point, once you’ve built a house.

When a text appear on the screen, I’d like to appear letter-by-letter, like someone is telling a story. The same as speech and actions, which happening.

