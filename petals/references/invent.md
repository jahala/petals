# /petals init --new

For a project that has no brand at all. You judge: what the product needs, which three directions are worth showing, what the mark could be. `petals` does the arithmetic: contrast, scales, look-alike colours, night versions. The owner chooses, twice, by eye. Work in the project; keep the drafts in a temporary folder outside it, since `receipt.md` records what the brand was made from.

## 1. Make sure there is nothing

- `.brand/` or `.petalsrc` exists: there is a brand. Stop and read it.
- The code has a style of its own (CSS custom properties, a theme config, chosen fonts, a logo): show the owner what you found and offer to extract it instead, with `references/extraction-guide.md`. An existing style is read, never replaced unasked.

## 2. Ask about the product

Ask one round, then a second only if the answers leave something open. Never ask about the look: people answer "clean and modern", which decides nothing. "Go ahead" skips the rest.

Round one:

1. Who is it for, and what is the one job it does for them?
2. Which end is it nearer: calm or loud, plain or playful, technical or warm?
3. What is fixed already: the name, a colour, a logo, a font you hold a licence for, an accessibility need?

Round two, only what is still open:

1. What would be wrong for these people? A word, a colour or a style they would distrust.
2. What do they do first? The words on the main button come from this.

A question nobody answered stays out of the brief. petals writes `undecided` in its place; never fill it with a guess. Write the answers down in the owner's words as `brief.json`, and take the `sample` words from the product itself, because the owner judges the directions with them on the page:

```json
{
  "job": "Tell a beekeeper which hive to open today.",
  "audience": "People with two to ten hives and a day job",
  "tone": ["calm", "exact", "never alarming"],
  "avoid": [{"term": "smart hive", "reason": "It promises more than a scale and a thermometer do", "use_instead": "hive monitor"}],
  "never": ["Never look like a farm supplier's catalogue"],
  "sample": {
    "headline": "Know which hive needs you today",
    "action": "See today's hives",
    "second": "Add a hive",
    "field": "Hive name",
    "hint": "What you call it when you walk up to it.",
    "error": "Two hives have this name. Give one of them another.",
    "cards": [
      {"title": "Hive 3 lost 400 grams", "text": "The others gained. Open it before noon."},
      {"title": "Too cold to open", "text": "11 degrees at two o'clock. Tomorrow is warmer."}
    ]
  }
}
```

`avoid` holds words, and needs a `use_instead` only when the owner has one: without it the check says "say it another way". `never` holds the looks and habits that would be wrong; they open the Don't list. `headline` is what the page would say at the top, where `job` is a note to ourselves. Take the example sentences you write in `voice.md` later from these words too.

It may also hold `industry`, `tagline`, `website`, `story`, and `fixed_face` when the owner has settled the heading face.

## 3. Draft three directions

Each direction is a different answer to "what is this product to these people?". Find the three ideas first; the colours and faces follow from them. Three moods of one idea are no choice. Name each file after its idea in one word, `lantern.json`. `name` inside it is the project's own name, the same in all three.

```json
{
  "name": "Skep",
  "idea": "A field notebook that has been out in the rain.",
  "key": {"hex": "#B5381E"},
  "accent": {"hex": "#2F5D73"},
  "page": {"day": "#D9DCC6", "night": "#1B2119"},
  "loudness": "quiet",
  "contrast": "standard",
  "shape": "soft",
  "density": "roomy",
  "faces": {"heading": "Bitter", "body": "Source Sans 3", "code": "Source Code Pro"}
}
```

| Field | What it takes |
|---|---|
| `key` | the main colour, any at all: `{"hex": "#…", "night": "#…"}`, or `{"hue": 0 to 360}` and petals finds the shade. The night may be left out, unless the day's colour looks dull there: a purple button on an orange page can be orange on purple. The owner's own colour also says how far it may move: `"hold": "exact"`, `"flexible"`, or `"bounded"` with `"within"`. A colour too light for words stays as it is, and words take the darker `primary-text`. |
| `accent` | the second colour, any at all: `{"hex": "#…", "night": "#…"}` or `{"hue": 0 to 360}` |
| `page` | the colour of the page itself, any at all: `{"day": "#…", "night": "#…"}`. The day may be dark. Without a night, petals makes one from the day |
| `loudness` | `quiet`, `balanced`, `loud`: how strong the colours are and how big the headings get |
| `idea` | one sentence the owner reads beside the page; it opens `DESIGN.md`. May be left out |
| `text` | `standard`, or `large` for 18px body text when readers need it bigger. May be left out |
| `contrast` | `standard`, or `high` when the audience needs it |
| `shape` | `sharp`, `soft`, `round` |
| `density` | `compact`, `roomy` |
| `faces` | families from `data/fonts.tsv`, all under an open licence |

- **Take the choice from the brief.** Be able to say, for each field, which answer led to it. A dashboard read all day and a festival poster do not share a density.
- **Take the colours from the product.** There is no palette to pick from. Look at what this product is about: its material, its place, its hour of the day, the thing people hold in their hands. A page can be the green of a ledger, the pink of a racing paper or the blue-black of a night shift. petals works out the card, the lines, the words and the status colours around the three you choose, and keeps every word readable.
- **Pick faces for this product.** The first families that come to mind are the ones every agent picks. Read down the table for the category you need and look at a few. Check that the face has the letters of the owner's language.
- **Spread them.** Any two directions differ in at least two of page, loudness, shape and density, have their own heading face, and have key colours nobody takes for each other.
- **Say what each one calls to mind.** Look at the whole of it: the letters, the colours, the marks together. Name the first three things a stranger would think of, and drop a direction when one of them would hurt. A folk-tale brief once got a heavy blackletter face with deep red and near-black on warm paper. Each part had a reason, and the owner saw the Third Reich.
- **Add no culture the brief does not name.** Where the owner lives, or their name, is no answer to a question. A tool for merging PDFs was once offered Norwegian names with a Norwegian feel; nobody had asked for one.
- **Question the reflex.** A cream page, a serif heading and one muted colour is where agents end up unasked, and people have learned to spot it. Let a direction look like that only when an answer in the brief leads there.
- **Keep what is fixed.** The owner's own colour goes into all three as `exact` unless they said it may move.

## 4. Let the owner choose

```bash
petals directions <one>.json <two>.json <three>.json --brief brief.json
```

It refuses a set whose directions are too alike, or too close to a project made lately, and says which. Change the idea, not one field until it passes. Then it opens the three pages in the owner's browser and prints the command that writes each one. A `LOOK` line names two colours people may take for one, or a colour that hardly shows on the page. Between an action and an error it is worth another colour; elsewhere a word or an icon is enough. A button that melts into the page needs another page, another colour or a border.

Ask which one they would use. "None of these" is a useful answer: ask what is wrong with the nearest one, add that to the brief, and draft three new ones.

## 5. Write the brand

```bash
petals system <picked>.json --brief brief.json --write .brand
```

Read every file it wrote as the owner will. Then:

- A `LOOK` line about colours asks for a word or an icon wherever a page uses both. One about a recent project means the two would look related: tell the owner, and draft again if that is wrong.
- A line marked `generated` is petals' choice. When the owner replaces a value, the mark goes with it.
- Leave `undecided` where it stands, and tell the owner which ones are theirs to answer.

## 6. Draw the mark

Skip this when the owner has a logo; copy theirs into `.brand/assets/` byte for byte.

Draw three marks as SVG, each from a different idea of what the product does. Put the idea in a `<desc>`; the owner reads it on the board.

- Start from one thing this product has that others do not. Initials, globes, sparks and speech bubbles fit anyone.
- Draw simple filled shapes or heavy lines on a small square such as 24 or 32 units, with nothing else in the file: flat hex colours from `.brand/tokens.css`, no text, gradients or styles.
- Look at it at 16 pixels before you show it. If you have to explain what it is, draw another.

```bash
petals marks <one>.svg <two>.svg <three>.svg
petals marks --use <picked>.svg
```

The first command refuses a drawing readers would lose something in, and says where; it has no opinion on style. It shows the rest beside the name, set in the heading face. The second writes the mark, its night version, its browser-tab tile and the wordmark into `.brand/assets/`, and the rules for using them into `identity.md`.

## 7. Give it controls

When the project will have screens, write its first buttons and fields where its styles live, and look at every state:

```bash
petals controls --write src/controls.css
petals controls
```

`references/components.md` says how a contract holds the pages you build next to them.

## 8. Finish

```bash
petals tokens --check
petals review --stop
```

Commit `.brand/`: this project is the brand's home. Tell the owner what was made, in a few lines: the direction they picked, what is still undecided, and that every generated value is theirs to change. From here it is a brand like any other, and `SKILL.md` applies.
