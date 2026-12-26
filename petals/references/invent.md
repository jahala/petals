# /petals init --new

For a project that has no brand at all. You find out what the project is, three agents who know nothing but that each design it, the owner picks one by eye, and you write the brand down from what was picked. Nobody fills in a form of colours and fonts, and there is no set to choose from: every brand comes from its own project.

## 1. Make sure there is nothing

- `.brand/` or `.petalsrc` exists: there is a brand. Stop and read it.
- The code has a style of its own (CSS custom properties, a theme config, chosen fonts, a logo): show the owner what you found and offer to extract it instead, with `references/extraction-guide.md`. An existing style is read, never replaced unasked.

## 2. Ask about the project

Ask one round, then a second only if the answers leave something open. Never ask about the look: people answer "clean and modern", which decides nothing. "Go ahead" skips the rest.

Round one:

1. Who comes to it, and what is the one thing they want done?
2. What would you like people to think of you, and what do you fear they might think?
3. What is fixed already: the name, a colour, a logo, a font you hold a licence for, an accessibility need?

Round two, only what is still open:

1. What would be wrong for these people? A word, a colour or a style they would distrust.
2. What is true of you and of nobody else in your field? Numbers, habits, places and people all help.

Write `designs/brief.md`: the answers in the owner's own words, and the facts about the project you found yourself, 100 to 300 words. The designers get nothing else, so particular things belong in it, and your own ideas about the look don't. A question nobody answered stays out.

A project often has pictures of its own: photographs, screenshots, clips, drawings. Look at each, and copy the best, fifteen at most, into `designs/material/`. Give them a `README.md` with a line for each: its size, what it shows, and what may be said of it. Leave out anything from an earlier look, because the designers would follow it. Without this folder they show the project in strangers' photographs.

## 3. Let three agents design it

You have talked with the owner and seen this project's code and your own earlier work, and all of it leaks into a design. An agent that starts with the brief alone looks at the project afresh. So start three, each with none of this conversation, on the strongest model you have, and with a browser. Give each a folder of its own, named with a plain word the owner can say:

```bash
mkdir -p designs/one designs/two designs/three
petals draw > designs/one/draw.txt
petals draw > designs/two/draw.txt
petals draw > designs/three/draw.txt
```

`petals draw` decides by chance where colour, lettering and surface begin. Agents who choose freely come back to the same few sets and find a good reason for each, so the start is not theirs to choose. Draw once for each folder and keep what comes: drawing until you like it brings the habit back.

Give each agent this, with the real paths filled in:

> Design the brand for the project in `designs/brief.md`, and show it in use. The project's own pictures are in `designs/material`: read its `README.md` first, and show the project in these alone. Follow `references/design.md` step by step; it starts from `draw.txt` in your folder. Write only in your folder, `designs/one`, and don't look at the other folders beside it. Leave there:
>
> - `index.html`: the screen or page most people meet first.
> - `second.html`: the screen or page where they do what they came for. Link the two.
> - `brand.css`: every style the two pages share, with each control in all its states. A third page has to work from this file alone.
> - `mark.svg`: the logo without the name, on a small square, in flat colours of the brand.
> - `DESIGN.md`: what the next designer needs to make another page in the same brand.
>
> Make what this project would really put in front of people, at the length it would really have. Fonts come from Google Fonts by link. Any other photograph is a real one under an open licence, credited in `DESIGN.md`. Invent no real companies, no named real people, no customer quotes and no awards. Look at your pages in a browser at 1440 and 320 pixels wide. Report in under 12 lines what you decided, what you made up, and what you are unsure of.

Leave the sentence about pictures out when there are none.

When you can't start other agents, design them yourself one after another, each from its own draw, and say so to the owner: they will be more alike.

## 4. Look before the owner does

Open every page at 1440 and 320 pixels wide, and do on it what a visitor came for.

- **What it calls to mind.** Look at the letters, the colours and the mark together, and name the first three things a stranger would think of. Set a design aside when one of them would hurt. A folk-tale project once got a heavy blackletter with deep red and near-black on warm paper. Each part had a reason, and the owner saw the Third Reich.
- **No culture the brief does not name.** Where the owner lives, or their name, is no answer to a question. A tool for merging PDFs was once offered with a Norwegian feel; nobody had asked for one.
- **What is fixed is kept**, and what the owner fears is nowhere in it.
- **What it says is true.** Hold every sentence about the project against the project's own records, and the lines in `material/README.md` with them: a wrong label there becomes a wrong sentence on the page.
- **What the law keeps for others.** Coats of arms, police and rescue emblems, and makers' badges come off the pictures before anyone outside sees them.
- **What it made up.** Prices, dates, promises and people are examples until the owner says otherwise. Have the list ready.

Send a fault back to the agent that made it, as what a visitor would trip over, and never as a solution. A design with a fault you can't get out is replaced with a new agent and a new draw.

## 5. Let the owner choose

```bash
petals review designs/one/index.html --note "one" designs/two/index.html --note "two" designs/three/index.html --note "three"
```

Give each note the design's own idea in a sentence, from its `DESIGN.md`. Ask which one they would use. "None of these" is a useful answer: ask what is wrong with the nearest one, add it to the brief in their words, and start three new agents with new draws. 

A wish about the one they picked goes to a new agent, because the one that made it is gone. Copy the picked folder to `designs/<picked>-2`, and give the agent that folder, the brief, the material, and `wishes.md`: the owner's own words, and what a visitor stumbles over on the pages. Name the stumble and never a solution. Show the result beside the one before it, until the owner would put it out.

## 6. Write the brand

The picked design becomes the brand's reference: the pages every later agent can look at. The other two go.

```bash
mkdir -p .brand
mv designs/<picked> .brand/reference
mv designs/brief.md .brand/reference/
mv designs/material .brand/material
trash designs
```

The third move is for a project with pictures of its own. Put the ones its pages don't show in the trash.

When the pages go straight into the product, that is their home, and no copy goes into `.brand/`. Name the product's files wherever this guide says `.brand/reference/`.

Then write `.brand/` from it with `references/extraction-guide.md`, sections 5 to 8. Its pages and its `DESIGN.md` are the source, so nearly every value is stated somewhere. Take each from the pages where the two differ.

- Every colour of words, areas, lines and controls gets a row and a job in `colors.md`, and every pair of words and ground its row in Contrast Pairings.
- A drawing with colours of its own moves into a file in `.brand/assets/`, and the page places it as a picture. Its colours belong to the picture. As rows in the palette they would be allowed on every button too.
- The idea, the light and material, the signature, how pictures are made and what the brand never does go into `DESIGN.md` under Visual Theme & Atmosphere. This is what keeps the tenth page from being a plain one in the right colours.
- Each control on the pages gets a contract that names its states and tokens: `references/components.md`. Its home is the file in `.brand/reference/` until the product has its own.
- What the owner did not answer gets a flag, as section 4 of that guide writes it. Never fill it with a guess.
- What no form has a column for, such as the name in a second language, goes in the nearest text.
- The line under the title of `DESIGN.md` says that petals invented this brand, on which day, and that every value is the owner's to change.

```bash
petals tokens
petals check .brand/reference/index.html
petals check .brand/reference/second.html
petals check .brand/reference/brand.css
```

`petals check` judges the one file you name, so give it any other stylesheet or script too. A finding is a value you forgot to write down or a slip on the page. Decide which, and mend that one, until each file exits 0 and you have read every warning.

## 7. Make the mark the brand's

Skip this when the owner has a logo; copy theirs into `.brand/assets/` byte for byte.

```bash
petals marks --use .brand/reference/mark.svg
```

It refuses a drawing readers would lose something in, and says where; it has no opinion on style. Otherwise it writes the mark, its browser-tab tile and the wordmark into `.brand/assets/`, a night version when the brand has a dark theme, a wordmark for light panels when the page is dark, and the rules for using them into `identity.md`.

When the owner likes the design and not the mark, draw three new ones, each from a different thing this project has that others do not, and show them with `petals marks <one>.svg <two>.svg <three>.svg`. Initials, globes, sparks and speech bubbles fit anyone.

## 8. Finish

```bash
petals tokens --check
petals review --stop
```

Commit `.brand/`: this project is the brand's home. Tell the owner in a few lines what was picked, what is still open, and which facts on the pages were made up. From here it is a brand like any other, and `SKILL.md` applies.
