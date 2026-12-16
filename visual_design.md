# Visual design

How the game looks in the terminal. Game rules are in `game_design.md`.

## Title screen
- When the game loads: MrGlMrGl ASCII art, shown once, centred.
- The game name under the art, like a caption for a picture.
- The menu below the name.
- Art: TODO (my drawing).

## Menu
- Header `== M E N U ==`, then the numbered options (`1) Start Level 1`, `2) Quit`), an empty line, then the prompt.
- Idea (MVP or later): fixed layout — the menu and the prompt stay in the same place; only the message line changes.
- Idea (v1 or later): choose with the arrow keys + Enter.

## Narrator (voice-over)
- Only for story moments.
- A block framed by a line of `@` above and below. The text inside is indented.

## Other events
- No frame. Marked with colour and/or italic.
- Small action results: plain indented text.
- Each answer has an empty line before and after it.

## Murloc speech
- Format: `MrGlMrGl: MrgGlArh? <'Where am I?'>`
- Name, then murloc words, then the translation in `<' '>`.

## Game messages
- The game itself speaks: not MrGlMrGl and not the narrator.
- Examples: `New actions are available!`, `New quest available!`
- Skeleton: plain text. MVP: italic + colour.

## Prompt
- `~> `

## Unknown command
- Answered in-world, not as an error message.
- Skeleton: plain text. MVP: grey italic.

## Screen rules
- Clear the screen when the game starts and when a level starts.
- No status line.
- House ASCII art only at the very end, when the house is built.
- The map is shown only on "check the map".

## Colours

| Text | Look |
|---|---|
| Title | cyan |
| `@` frame | sand / light brown |
| Narration | italic, off-white |
| Murloc name | bold green |
| Murloc speech | green |
| Translation `<'...'>` | italic green |
| Prompt `~>` | blue |
| Player input | bold white |
| Unknown command | italic grey |
| Game message | italic, colour: TODO |

- Made with ANSI escape codes (no library).
- Italic doesn't work in every terminal: test it first.

## Stages
- Skeleton: plain text, but already with the `@` frame, the speaker format, the prompt and clearing the screen.
- MVP: colours + italic, letter-by-letter text, random wrong-input phrases.

## Example screen

```
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    A wave throws a small murloc onto
    the warm sand of a quiet lagoon.
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

MrGlMrGl: MrgGlArh? <'Where am I?'>

~>
```

## Help
- MrGlMrGl's line, an empty line, then the actions he can do now as a list (`- Look around`, `- Help`, `- Quit`), then an empty line.
- Secret actions are never listed.
