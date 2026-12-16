# Murloc: game design

How the game works: the hero, the world, the actions and the rules.
How the screen looks (colours, frames, letter-by-letter text) is in `visual_design.md`.

Stages: **skeleton** (first playable version, everything succeeds) → **MVP** (dice, storage, risk) → **v1** (stats, map, save/load).

## Story

- The player plays as a murloc named **MrGlMrGl**.
- He starts in a very beautiful and peaceful lagoon, which he has chosen as his place to live.
- Goal of level 1: build a house in the lagoon.
- TODO: the full lore, stories and phrases. I'll write them later, in parts.
- Until then, the texts in the game are kept simple: they only show the idea.
- **Quest start:** the first search in the lagoon finds a small bag that a traveller has lost. Inside is a **strange recipe**: the list of parts for the house. Reading it (`inspect strange recipe`) starts the quest. It keeps the name "strange recipe" for the whole game and can't be dropped.

## The hero

- MrGlMrGl has default parameters that decide whether his actions succeed or fail.
- The parameters come from D&D: Strength, Dexterity, Constitution, Intelligence, Wisdom, Charisma.
- Stage: v1.

## Locations

1. **MrGlMrGl's lagoon.** This is where he will build his house and live.
2. **The sea nearby.** You can find stones and shells here. Shells have a higher chance to drop than stones. With good luck you can also find the hidden sea cave (see "The map is found, not given").
3. **The bamboo forest nearby.** You can find bamboo sticks here, but a stick must be the right size. The player can try to take a bamboo stick that is still in the ground, or a broken one from the ground, but the chance is low: bamboo is strong, the murloc is quite weak, and he has no tool for it (a saw, an axe or a knife). You can also find stones here, with a slightly higher chance than at the sea.
4. **The reed field close to the forest.** You can't find this location from the lagoon or the sea. You can find reed here, and stones with a low chance.
5. **The old human camp.** You can find rope here, and building tools with a low chance. Without these tools, the chance to build the house on the first try is lower. With an extremely low chance you can find a picture (recipe) of a fishing rod. From the lagoon you can see this place with a very low chance, but you can't get there from the lagoon and you don't know the way. You can also find this place from the bamboo forest.

### Paths

- lagoon ↔ sea
- lagoon ↔ bamboo forest (a cliff path, found by "look around" in the lagoon)
- bamboo forest ↔ reed field
- bamboo forest ↔ old human camp
- reed field ↔ old human camp

### What MrGlMrGl can see

What he can see from a place is not always where he can go.

- From the sea: the lagoon and the bamboo forest.
- From the old human camp: the bamboo forest, the reed field, the lagoon and the sea.
- From the bamboo forest: he can't see the lagoon (the forest is too deep), but he can still go back there.

### Finding paths

- When MrGlMrGl arrives at a new place, he knows only the way back.
- "Look around" finds the paths of the place.
- Skeleton: one "look around" finds all paths of the place at once. A place where he has looked around keeps its paths. A place where he has only been, without looking around, knows only the way he came last time.
- MVP: "look around" rolls a d20. The roll decides how much is revealed: only the description of the place, or the description and one new path. Paths are found one at a time. Each place remembers its own found paths.

### House parts

6 bamboo, 4 reed, 5 stones, 2 rope, 4 shells.

### Items in each place

- Sea: shell, stone.
- Bamboo forest: bamboo, stone.
- Reed field: reed, stone.
- Old human camp: rope.
- Lagoon: only the lost bag, once (see "Story"). 
- Places never run out of items.
- Skeleton: one search finds one of each item of the place. Chances: MVP (see "Locations").

## Main menu

- Options: Start level 1, Quit.
- The player can type the number or the name, in any letter case, with extra spaces.
- Wrong input → an in-world message, and the prompt again.
- Stage: skeleton. Later idea (v1 or later): choose with the arrow keys + Enter.

## Actions

Which actions are available depends on the location (see "Actions depend on the place").

1. **Look around**: describes what you see and checks for new paths, because at the start you don't know where to go. It can fail on a bad dice roll, with a message such as: "You squint to look around, but the wind blows dust into your eye. It hurts terribly. You can't see anything."
   Stage: skeleton (always succeeds, finds all paths at once); dice, failing and one path at a time: MVP (see "Finding paths").
2. **Go to a location**: type `go to <location>`, for example `go to lagoon`, in any letter case. MrGlMrGl can go only to a place he knows the way to. A short line describes the journey, and he arrives there. `go to` without a place: MrGlMrGl answers in-world (he asks where to go).
   Stage: skeleton.
   **Far travel (later):** the player can travel from a far location to the one they want, and the journey through each location on the way is described. Example (an idea, not the final text): "You walk through a reed field and see a fox trying to catch a rabbit. At last you leave the field and reach the bamboo forest. The route you chose was hard, but you made it to the lagoon." Far travel is allowed only when all areas are open and every place has been looked around in.
   Stage: v1.
3. **Search the area**: type `search the area`. MrGlMrGl searches the place and says what he has found, for example `You've found: shell, stone.` In a place with nothing to find: `I've searched this area and there is nothing in here.`
   - Searching again in the same spot finds nothing new. He says what is still lying there (`I've already searched this area and I still see: …`) or that there is nothing in here. To search again for real, he has to move: walk around, or go to another place.
   - It can also fail, with a message like in "Look around". The fail messages for each action will be written later.
   Stage: skeleton (always succeeds); failing with dice: MVP.
4. **Walk around the area**: type `walk around`. Stops the player from repeating the same search again and again: after a search, MrGlMrGl has to walk around (or go to another place) before the next search finds anything.
   - Moving away leaves behind the found items he didn't collect. Only walk around and go to do this; other actions keep the found items.
   - At the sea it is **swim around**, not walk around: a murloc doesn't walk in the sea.
   Stage: skeleton (moved from MVP on 9 Dec); swim around at the sea: later.
5. **Collect an item**: type `collect <item>`, for example `collect shell`. Takes one item that the search found. That item is then gone from the place until the next search.
   - Before the bag is found, items go into MrGlMrGl's hands. After that, they go into the bag (see "Hands and bag").
   - `collect bag` takes the lost bag, even with full hands.
   - `collect` unlocks only after a search finds something.
   - `collect` without an item: `I'm wondering... What should I collect?` An item that is not here: `There is no rope here.`
   - Collecting works with the bag closed.
   Stage: skeleton.
6. **Open the bag**: type `open the bag`. Shows what is inside, one line per item (`shell: 2`). Available from the start.
   - Before the bag is found, MrGlMrGl remembers that he has no bag and shows what he holds in his hands.
   - Opening the bag unlocks `drop` and `inspect`. Closing it locks them again.
   - The bag stays open until MrGlMrGl does something that needs his hands or moves him: look around, go to, walk around, search the area, build a house and dance close it. Help, collect, inspect, quests, joke, where am i and open the bag keep it open.
   - Later: a story sentence instead of counts ("There are 2 shells in the bag", with correct plurals), and fill words instead of numbers ("The bag is almost full.").
   Stage: skeleton (counts, open/closed bag); sentence, plurals and fill words: MVP.
7. **Drop an item**: type `drop <item>`. Works for the hands and for the bag, only while the bag is open and not empty. Messages: `Shell is dropped.`; no item → `I'm wondering... What should I drop?`; not in the bag → `There is no rope in the bag.`; not in the hands → `I don't have a rope.`
   - Quest items can't be dropped: `I can't drop a quest item.`
   Stage: skeleton.
8. **Storage**: a place in the lagoon for items that don't fit into the bag. Built with a separate action, `build a storage`. Idea: it is a secret action that needs 10 stones.
   Stage: MVP.
9. **Build a house**: type `build a house`. It needs all 21 house parts in the bag.
   - It unlocks in the lagoon when the recipe has been read and at least 7 house parts are in the bag. Extra parts of one kind don't count: 7 stones count as 5. The game checks this on arrival in the lagoon and when the recipe is read there for the first time.
   - Once unlocked, it stays unlocked.
   - Outside the lagoon: `I won't build in this location.`
   - No house parts: `I don't have enough materials to try...`
   - Some parts are missing: `I still need more materials.` Nothing breaks.
   - All parts: the house is built (see "End of the level").
   - MVP: building rolls the dice, and a failed try can destroy some parts. Without tools it takes at least 2 tries.
   Stage: skeleton (always succeeds with all parts); risk: MVP; tools: v1.
10. **Check the quests**: type `quests`. Shows the list of received quests with a short description. Unlocks when the first quest is received.
    Stage: skeleton (list); which requirements are done: later.
11. **Check the map**: shows the parts of the map that have been revealed. Places are added once the player has seen them. Drawn in ASCII, with the unknown parts hidden like a fog of war. The map must be found first (see "The map is found, not given").
    Stage: v1.
12. **Save the game**: saves the game at this point.
    Stage: v1.
13. **Quit**: saves the game and quits. Kernel signals are handled too: Ctrl+C saves before exiting, or better, asks the player whether they really want to exit. Ctrl+D (end of input) quits with the goodbye line, like `quit`.
    Stage: quit and Ctrl+D in skeleton; save and Ctrl+C: v1. Idea for v1: in a real terminal, Ctrl+D is ignored, as if it was never pressed.
14. **Go back to the menu**: saves the game and goes back to level selection.
    Stage: v1.
15. **Help**: see "Help" below.
    Stage: skeleton.
16. **Secret actions**: never shown in help. Easter eggs.
    - `dance`: MrGlMrGl wiggles his fins. Nothing happens.
    - `joke`: MrGlMrGl tells a joke. In v1 it tells a random murloc-style joke from a pool of jokes.
    - `where am i`: MrGlMrGl says where he is.
    - `locs` (for testing): shows the places he can go now. May be replaced by the map later.
    Stage: skeleton.
    More hidden actions will be added over time
17. **Inspect an item**: type `inspect <item>`. Describes an item from the hands or the bag. Available while the bag is open.
    - The first `inspect strange recipe` shows the house parts and starts the quest: `New quest available!`
    - No item: `Inspecting... But what? That's a good question.` An item he doesn't have: the same answers as in "Drop an item".
    Stage: skeleton (placeholder descriptions); real descriptions: with the lore.

Actions 12, 13 and 14 should not be in the normal list all the time. They live under a separate "system actions" command. Stage: v1.

More actions may be added later.

## Rules

### Wrong input

- MrGlMrGl has several phrases for a wrong input; one is picked at random each time.
- Stage: MVP (needs `random`).

### Help

- Ask with the short command `help`. (5 Dec: the long question "What can I do here?" was dropped — nobody types it when `help` exists.)
- The answer: MrGlMrGl says a line in-world, then a short list of the actions he can do now.
- Stage: skeleton.

### Actions depend on the place

- Each location has its own actions.
- Actions unlock step by step. At the start, only "look around", "open the bag", "help" and "quit" are available. New actions appear when the player finds something or something happens. Example: "go to" unlocks when the first path is found.
- The game shows "New actions are available!" only the first time MrGlMrGl learns an action, not every time it unlocks again (a game message, see `visual_design.md`).
- The player must never get stuck: there is always at least one useful action, and system actions (help, quit) always work.
- Stage: simple unlocks in the skeleton; full step-by-step unlocks later.
- Unlock order in the skeleton: look around → go to, walk around → search the area → collect. Open the bag → drop, inspect. Read the recipe → quests. 7 house parts → build a house.

### Hands and bag

- Before the bag is found, MrGlMrGl carries items in his hands: up to 4 items of any kind. After that: `My hands are full. What if I had a bag...`
- When he takes the bag, everything from his hands goes into it. He doesn't carry items in his hands any more.
- The bag holds 22 items: the recipe and exactly 21 house parts. An extra item takes the place of a needed part, so the player has to drop it.
- Stage: skeleton.

### Chance grows with each try

- When an action can fail (look around, search, collect), every failed try makes the next try more likely to succeed. Finding a needed item should never take annoyingly long.
- Stage: MVP (with dice). Also used for the sea cave.

### No status line

- There is no status line on the screen. The player learns things through actions (look around, check the bag, check the quest).
- Few technical messages on the screen.
- Stage: skeleton.

### The map is found, not given

- The map is an item the player must find.
- Where: a hidden sea cave. The chance to find the cave is low at first and grows with each try.
- Inside: a dead pirate with a chest of shiny but useless coins and diamonds, and the map.
- The player needs the bag to carry the map.
- The map is shown only on "check the map".
- The game can be won without the map.
- Stage: v1.

## End of the level

- The level is complete, and the game ends at this point, once the house is built.
- After the win: a success text and `The End.`, then a pause, then the main menu. The pause is temporary.
- Later (v1.3 or later): a new quest after the house, and "Start next level" in the menu.
