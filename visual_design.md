# Visual design

How the game looks in the terminal. Game rules are in `raw_game_design.md`.

## Title screen
- When the game loads: MrGlMrGl ASCII art + the game name, shown once, centred.
- The menu is below the art.
- Art: TODO (my drawing).

## Narrator (voice-over)
- Only for story moments.
- A block framed by a line of `@` above and below. The text inside is indented.

## Other events
- No frame. Marked with colour and/or italic.
- Small action results: plain indented text.

## Murloc speech
- Format: `MrGlMrGl: MrgGlArh? <"Where am I?">`
- Name, then murloc words, then the translation in `<" ">`.

## Prompt
- `~>`

## Unknown command
- Answered in-world, not as an error message. Grey italic.

## Screen rules
- Clear the screen when a level starts.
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
| Translation `<"...">` | italic green |
| Prompt `~>` | blue |
| Player input | bold white |
| Unknown command | italic grey |

- Made with ANSI escape codes (no library).
- Italic doesn't work in every terminal: test it first.

## Stages
- Skeleton: plain text, but already with the `@` frame, the speaker format and the prompt.
- MVP: colours + italic, letter-by-letter text.

## Example screen

```
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    A wave throws a small murloc onto
    the warm sand of a quiet lagoon.
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

MrGlMrGl: MrgGlArh? <"Where am I?">

~>
```
