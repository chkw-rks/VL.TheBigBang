# Patching rules for VL.TheBigBang

How chk wants the example patches built and laid out, collected while building chapter 38 (Dec 2026).
Chapter 38 is the reference patch. Structure, voice and content decisions are in `part-v/part-v-context.md`.
Add a rule here whenever chk corrects something that applies to more than one chapter.

## Layout

- Columns start at x = 72, 552, 1032, 1512, 1992 (step 480), y = 196. Text boxes are 400 wide.
- Text flows across columns. A column does not have to start with a headline: when a section gets long, continue it at the top of the next column, and put the next headline below in the same column if it fits.
- Break columns only between text blocks, and keep a patch in the same column as the text above it that it belongs to.
- A column can run down to about 1800 px. Fill it before starting the next one, rather than spreading a section thinly over many columns. Keep examples that build on each other (Vector2, then Circle) in the same column.
- Live patches are indented about 28 to 38 px from the left edge of the text.
- Gaps around text, box to box: 37 px below the main headline (title box ends at 159, columns start at 196), 6 px from a headline to its text, 35 to 40 px from a text to the next headline, about 60 px from a patch to the next headline or text. All as in the earlier chapters.
- From a text to its patch: about 42 px. The earlier chapters use about 17 px, but chk asked for more in chapter 38.
- Follow the way the earlier chapters are laid out; when unsure, look at or measure a comparable patch there.
- Vertical gaps inside a patch, box to box, as measured in 29 earlier chapters: input IOBox to node about 20 px, node to IOBox about 20, IOBox in the middle of a chain to the next node about 30, node to node about 40 (at least 30).
- Align nodes and IOBoxes vertically to the editor grid of 10 px, as chk places them by hand: nodes and one-line IOBoxes at y = multiples of 10, taller IOBoxes 1 px lower (411, 541). Put nodes that belong together in one row at the same y. Horizontally, straight links decide. The grid comes before the exact gap values, which may be off by up to 10 px. Text boxes are not on the grid.
- Do not show the same example twice in one chapter. If the text can refer to an example that is already there, leave it at that.
- A definition sits next to the patch that uses it, not above it.

## Patches

- Links are straight vertical lines wherever manageable. A slightly tilted link looks wrong: line the box up with the pin to the pixel (IOBox x = pin x + 2) and check in a close-up. A slanted link is only fine when straightening it would bend others, or would make it extremely long.
- To get there: stagger the input IOBoxes so each sits right above its own pin, order the Group inputs to match the nodes above them, and stack several nodes like stairs (20 px per step) so each output drops onto its own Group pin. Leave about 40 px between the steps.
- Color IOBoxes keep the default size, 136 x 15.
- Leave values that the text does not mention out of the pins, e.g. the stroke width sits inside the ColoredCircle process.
- Leave enough room between IOBoxes that a label does not touch the next one.
- Show complex types in an IOBox large enough for their content: Circle about 140 x 61 or more, a Record like Thing 261 x 71. A Record only shows its properties there with "Show object details" enabled in the settings and vvvv restarted.
- Make examples interactive where it fits, in the tradition of the earlier chapters: mouse input, a Skia `Renderer` window with a title, and a `Label` such as "Hover over the circle." Chapter 28 (Collision) is the model. Otherwise animate them, e.g. with an LFO and a SineWave.
- Reusing examples from earlier chapters is fine. When the text refers back to one (like ColoredCircle), repeat it next to that text.
- If an example is not interactive, its rendering can be shown inside the patch: Skia `Renderer (OffScreen)` into an IOBox of about 240 x 160. That IOBox does not receive the mouse, so mouse examples need a `Renderer` window.
- Use only nodes that this chapter or an earlier one explains.
- Do not change the chapter text while building patches; suggest changes to chk instead.
- Short comments inside a patch are welcome where a node does not explain itself, e.g. Join and Split, which both just read "Vector". One short sentence, font size 7 (smaller than the running text, as in chapters 8 and 30), box 19 px high, close to the right of the node (about 10 px) and at its height.
- Replace every "PATCH, build by hand" box with the live patch.

## Working with vvvv-cli

- Work only in the 8.2-cli editor. Leave vvvv 8.1 out of it until chk says otherwise.
- chk edits the patches by hand in the same editor. Run `pull` before every change, build on what is there, and never move something back that chk moved.
- Do several related changes in one `apply`, as each apply is one undo step.
- State a layout line for everything you add. Without one, the CLI places it itself and may move existing boxes.
- `comment#N` names are renumbered on every apply. Find a comment by its text or position, never by a remembered number.
- A comment above a statement is named after it (`comment v6`). To delete or replace a comment, keep the other comment blocks and the blank lines between them as they are, or boxes get recreated elsewhere.
- Deleting or merging headline and text boxes through `apply` can recreate or shift other boxes, link boxes above all. Try it on a scratch copy first. What works: check that the editor matches the file, save, `close`, remove or merge the `<Pad>` in the `.vl` itself, `run`. This clears the undo history.
- Paragraphs that follow each other without a patch in between go into one text box, with a blank line between them.
- `Switch` with a Boolean index: `Input` is used for False, `Input 2` for True.
- Look at a snapshot after each change, and at several for anything animated. Then `check`, then save.
- Delete the `.vvvv` folder from `help/` when done, as the package includes everything in `help/`.
- Saving stamps the file with the 8.2-cli version. Chapters 0-37 are mostly on `LanguageVersion="2026.8.0"`: remind chk to set it back before publishing.
- Do not commit unless chk asks.

## Status (24 Dec 2026)

- Chapter 38: patch built, text reviewed with chk, saved in the 8.2-cli editor.
- Next: chapter 39 (Custom Operations), from its draft in `part-v/`. The Logger example for Dispose is not final (chk).
- The dead link `language/types.html` is replaced by `language/patches.html` in 38, 40, 41 and 43. It is still in `part-v/The Origin of Life.vl` and `part-viii/mutable-collections.md`.
- Chapters 38, 40, 41, 43, their drafts, these rules and `.claude/CLAUDE.md` were not committed yet.
- Before publishing: version stamp of chapter 38 back to `2026.8.0`.
