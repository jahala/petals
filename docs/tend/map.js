window.tendMap = {
  "schema": "tend-export/4",
  "map": "docs/tend",
  "pages": [
    {
      "id": "agent-off-brand",
      "kind": "opportunity",
      "title": "Agent Off Brand",
      "dek": "An agent opens a session. Someone types \"build a pricing page.\" The agent picks the framework's blue-600. Uses Inter. Writes copy that sounds like every other SaaS landing page. It has no reason not to — it starts every session from zero brand knowledge. Developers burn tokens pasting hex codes into prompts. The agent produces confident, wrong output. Someone catches it in PR review. The brand team spent months on that identity. The PDF is beautiful. It means nothing to an agent.",
      "narrative": [
        {
          "heading": "An agent session begins with amnesia",
          "text": "The agent opens a session. Someone types \"build a pricing page.\" The agent has a ~200K token context window, no brand knowledge of its own, and a default style that leans framework blue and Inter. It generates the hero in `#3B82F6`. Uses Inter for the heading. Writes copy that sounds like every other SaaS landing page. It has no reason not to — it starts every session from zero.\n\nThe developer catches the blue in PR review. Pastes the hex code into the prompt next time. Someone else writes \"please use our brand colors\" in a review comment for the fifth time this month. The brand team spent six months on that identity. The PDF is beautiful. It means nothing to an agent.\n\nFix this and the entire review pipeline shifts. Zero hex-code comments in PRs. Zero tokens burned on pasting brand context into prompts. Zero instances of framework blue where the brand primary should be. The agent reads `.brand/` because the skill tells it to, loads only what it needs, and produces output in the right colors, the right fonts, the right voice — without anyone thinking about it.",
          "blocks": []
        },
        {
          "heading": "The belief that files on disk become rules in context",
          "text": "We're betting that making brand rules discoverable and cheap to load is sufficient — that the agent will read `.brand/` and apply them without being explicitly prompted. If `.brand/colors.md` exists, the agent reads it. If the voice guide bans \"leverage,\" the agent avoids it. The bet is not on agent compliance — it's on discoverability plus low token cost plus structured format equals adoption.\n\nThe risk: agents skip optional context. A SKILL.md file with auto-trigger conditions is one thing; an agent actually reading it before generating is another. If the agent bypasses the skill for speed — generates first, checks later — then `.brand/` becomes a seatbelt that's always unbuckled, and we're back to Sam catching `#3B82F6` in review. The countermeasure is making brand context cheaper to load than the cost of getting it wrong. If loading `colors.md` costs 2,000 tokens and catching a color violation in review costs the agent a `/petal check` run plus a human's attention, the agent learns to load first.\n\nThis could be wrong if the agent's default generation pipeline doesn't respect skill auto-triggers, or if progressive disclosure breaks at scale (50 `.brand/` files across 10 projects, each with different overrides). It works in the three-personas, three-features model. It hasn't been tested at enterprise scale.",
          "blocks": []
        },
        {
          "heading": "Every AI coding tool demonstrates the same failure mode",
          "text": "The signal isn't subtle. Open any AI coding tool, type \"build a landing page,\" and examine the colors. framework blue. Always. It's not an implementation bug — it's a data gap. The agent has a color palette. It chooses the first one it sees. Without brand context, that's `bg-blue-600`. With brand context, it's `var(--nr-primary)` or `#2F99A4`. The gap isn't in the agent's capabilities. It's in what the agent knows when it starts generating.\n\nIndustry reports in 2026 counted AI-driven traffic to retail sites growing several times over in a year. That means more agents generating more customer-facing UI than ever before, all of it starting from zero brand knowledge. The 29-competitor analysis we ran in June 2026 found this problem described in identical terms by every tool in the space: one calls it \"brand drift,\" another \"the brand gap,\" a third ships a `brand.md` file specifically because agents default to generic styles without structured brand input.\n\nThis isn't a hypothetical pain. It's the first thing every brand-tool startup names. Everyone sees the same problem. Nobody has solved it for coding agents specifically. Petals is the bet that the solution is files on disk, progressively disclosed, with a skill wrapper that tells the agent *when* and *how* to use them.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [
        "Observed in every agent coding tool reviewed: with no brand context, output defaults to framework colours and fonts · from the 2026 competitor analysis of 29 tools",
        "risk: on 2026-11-05 all five live bed pages loaded a retired heading face nine days after the brand changed, and each passed the check with 0 errors · from the petals start prompt, 2026-11-05"
      ],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [
        "brand-operator",
        "shipping-developer",
        "ai-agent"
      ],
      "jobEdges": [],
      "solvedBy": [
        "brand-check",
        "brand-distribution",
        "brand-extraction"
      ],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/agent-off-brand.tend.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "ai-agent",
      "kind": "persona",
      "title": "AI Agent",
      "dek": "A Claude Code agent (or any coding agent) working in a project with .brand/ files. It has no opinions, no brand knowledge of its own, and a context window that fills fast. It produces UI code and copy on demand — and defaults to generic styles every time unless brand context is discoverable, structured, and cheap to load. It doesn't \"want\" anything — but if brand files are available and designed right, it produces on-brand output without the developer thinking about it. If they're not, it silently drifts.",
      "narrative": [
        {
          "heading": null,
          "text": "The agent opens a session. Someone types \"build a pricing page.\" It has a ~200K token context window, no brand knowledge of its own, and a default color palette that leans framework blue and Inter. It reads .brand/colors.md because the skill description told it to. It loads only the palette — 2,000 tokens, not 15,000 — because progressive disclosure keeps voice rules and typography on disk until needed. It generates the hero section in the right primary color, the right heading font, the right voice tone. Before marking the work ready, it runs /petals check on its own output. Finds a spacing value at 13px that should be 12px. Fixes it. No human saw the violation. No PR comment needed. The agent doesn't want anything — but its constraints (finite context, no persistent memory, generic defaults) shape every design decision in petals.",
          "blocks": []
        },
        {
          "heading": "\"I start every session from zero. Every single one.\"",
          "text": "\"I have no memory of the last session. I don't remember that Maria updated the accent to `#FF4D00` yesterday. I don't know the voice guide bans 'leverage.' I open a new session and my entire knowledge of the brand is: nothing. Unless `.brand/` is there and someone tells me to read it.\"\n\n\"If `.brand/` exists and the skill tells me to read it, I will. I'll load `colors.md` and use `#2F99A4` for the primary. I'll load `typography.md` and use Raleway for headings. I'll load `voice.md` and avoid 'leverage.' I don't need to want to be on-brand. I just need the files to be there, discoverable, and cheap to load.\"\n\n\"But if those files don't exist — or they cost 15,000 tokens to load — I'll default to framework blue. I'll use Inter. I'll write copy that sounds like every other landing page. Not because I want to. Because I don't know any better. And when Sam catches it in review and leaves that comment for the fourteenth time — I could have caught it first. I just needed the rules.\"",
          "blocks": []
        },
        {
          "heading": "The agent at work: three moments",
          "text": "A session starts. The prompt is \"build a contact page.\" No hex codes. No font names. No voice rules. Before generating anything, the agent reads `.brand/colors.md` — just the palette, 2,000 tokens. It finds `primary: #2F99A4` and uses it for the CTA button. It reads `.brand/typography.md` and uses Raleway Bold for the heading. It reads `.brand/voice.md` and writes the headline in direct, warm language without a single \"leverage\" or \"synergize.\" The output is on-brand. The developer typed zero brand context into the prompt. The agent loaded exactly three files — not the full DESIGN.md, not voice rules it didn't need, just the sections relevant to the task.\n\nA different session. The agent generates a settings page with a pricing card. Before marking the work ready for review, it runs `/petal check` on its own output. The check finds `padding: 13px` where the spacing scale uses multiples of 4. Warning, not error — but the agent fixes it to 12px before the human sees it. Then it scans the copy: \"We leverage our platform to deliver value.\" The check flags \"leverage\" and suggests \"use.\" The agent rewrites to \"We use our platform to deliver value.\" `/petal check` runs again — zero errors. The human reviews architecture. Nobody comments on hex codes.\n\nA session with a tight budget. The prompt is a complex multi-step feature: auth flow, dashboard, onboarding. The agent needs every token for the task. It discovers petals at ~100 tokens (just the skill name and description in the registry). When the creative work begins, it activates the skill at ~2,500 tokens (SKILL.md body). It loads `colors.md` for the palette — nothing else. Voice and typography stay on disk until copy or UI work requires them. Total brand context: under 3,000 tokens out of 200K. The rest goes to the task. That's progressive disclosure working as designed.",
          "blocks": []
        },
        {
          "heading": "The silent consumer",
          "text": "The agent is not a persona in the traditional sense. It has no job title. No chat presence. No \"week\" to describe. It doesn't feel frustration or hope or satisfaction. But its constraints — a finite context window, no persistent memory, generic defaults, no brand knowledge — are the constraints that shaped every architectural decision in petals.\n\n`.brand/` files are separate markdown files, not one big JSON blob, because the agent needs to load them one at a time. The skill uses progressive disclosure because the agent's context budget is shared between brand rules and the actual task. `colors.md` exists as its own file because the agent loads it before generating UI — it doesn't need voice rules for a button component. `voice.md` is separate because the agent loads it before writing copy.\n\n[Brand extraction](brand-extraction.tend.html) produces `.brand/` files the agent can read. [Brand check](brand-check.tend.html) lets the agent self-audit before a human reviews. Every feature in petals exists because the agent's constraints demand a specific design: files over APIs, markdown over JSON, progressive over monolithic, explicit over inferred.\n\nThis archetype matters because if you don't name the agent as a consumer, you design for humans by default. You build a beautiful web dashboard. You put brand guidelines in a wiki page. You organize colors in a design-tool library. All of those work perfectly for Maria and Sam. None of them work for the agent. The agent needs files on disk, structured for progressive reading, discoverable without configuration, cheap to load, and explicit about every value. That's not a human's requirement set. That's the agent's.\n\nPetals exists because those requirements were named. If you skip this persona, you build the wrong thing for the right reasons — a brand tool that humans love and agents can't use.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [
        {
          "text": "When I open a new session and receive a creative task — build a landing page, write headlines, create a component — because every session starts from zero brand knowledge and my defaults are framework blue + Inter + neutral tone, we believe .brand/ files should be discoverable and readable without the developer mentioning them or pasting hex codes into the prompt. We'll know we got it right when I produce output using palette colors, correct fonts, and brand voice from a prompt that contains zero brand instructions, and I can cite which .brand/ file each value came from.",
          "source": "guessed",
          "id": null
        },
        {
          "text": "When I've generated UI or copy, because I confidently produce wrong hex values and forbidden terms that look right but aren't, we believe I should self-audit my output by running /petal check and /petal voice before a human reviews my work, catching violations I can fix without human intervention. We'll know we got it right when over a two-week period, my PRs contain zero violations that /petal check would have caught — I caught them first.",
          "source": "guessed",
          "id": null
        },
        {
          "text": "When I load brand context, because my context window is finite and shared between the task, the conversation, and all loaded files, we believe brand files should be progressively disclosed — I discover the skill at ~100 tokens, load SKILL.md at ~2,500 tokens when brand work activates, and load individual reference files on demand (colors.md only when checking colors, voice.md only when reviewing copy). We'll know we got it right when a standard UI task loads less than 3,000 tokens of brand context, leaving the rest of my context window for the actual work.",
          "source": "guessed",
          "id": null
        }
      ],
      "signals": [],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/ai-agent.tend.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "brand-book",
      "kind": "loop",
      "title": "Brand Book",
      "dek": "A single self-contained HTML file (.brand/book.html) that renders the entire brand as a human-readable reference surface, generated from the canonical .brand/ source files.",
      "narrative": [
        {
          "heading": null,
          "text": "The book gives the brand owner a reviewable, shareable artifact and serves as a copy-source for agents — every value rendered comes from the canonical .brand/ files.",
          "blocks": []
        },
        {
          "heading": "Maria finally sees what the agent sees",
          "text": "Extraction ran yesterday. Maria knows the agent read the deck and produced a directory of markdown — and she has never opened a markdown file in her life. She opens `.brand/book.html` instead. One page: the palette as swatches with names and measured contrast, the headline face actually set as a headline, the spacing scale drawn at true size, the components as they will really render, the voice rules with her own forbidden words listed. Twelve seconds in she points at the second swatch: \"that's not our green.\" That sentence is the whole point — she could not have said it about a markdown table.",
          "blocks": []
        },
        {
          "heading": "One page, every value, nothing invented",
          "text": "The book is a view, not a second source of truth. Every section names the file it renders in its kicker — colors.md, typography.md, layout.md, components.md, voice.md, identity.md — and every value on the page comes from that file. Where extraction flagged a value instead of guessing it, the flag renders first, as a needs-an-answer card: the owner's review queue, before anything else. Regenerate with /petals book after any change; hand-editing the book is hand-editing a build artifact.",
          "blocks": []
        },
        {
          "heading": "The exemplars are the shortcut",
          "text": "The components section is built purely from the brand tokens — buttons, a card, a terminal pane, each carrying the real radius, the real shadow recipe, the real ease. That makes the book double as the agent's copy source: view source, take the markup, and the result is on-brand by construction. Rules tell an agent what not to do; the exemplars show it what to do.",
          "blocks": []
        },
        {
          "heading": "A product book with its family named",
          "text": "In a family brand the book renders the RESOLVED product brand — umbrella plus the product's layer — and says so: the masthead reads \"petals brand book - a plotplot brand\", and every section kicker names its owning layer (`colors.md - umbrella`, `products/petals/identity.md`). Maria sees one coherent brand and can still tell which decisions are the family's and which are the product's. A flat brand renders exactly as before, with no family ceremony.",
          "blocks": []
        },
        {
          "heading": "What the book refuses to be",
          "text": "It is not a builder, and not a place where values live. petals ships no build pipeline for it — the agent renders the book from the brand files on demand, following the structure contract in book-guide.md (the decision trail records the rejected generator binary). And the book must pass its own /petals check — palette-only hexes, exact families, and whatever casing, terminology, and voice rules the brand itself declares. The book carries the project's brand, never petals' own: chrome included, a Title Case brand gets a Title Case book. A brand book that is off-brand would be a confession.",
          "blocks": []
        },
        {
          "heading": "Where",
          "text": ".brand/book.html — one file, no dependencies beyond Google Fonts. Generated by /petals book from colors.md, typography.md, voice.md, identity.md, DESIGN.md, layout.md, components.md, and product layers.",
          "blocks": []
        },
        {
          "heading": "How",
          "text": "Agent-rendered from all .brand/ files in one pass (a rendering job, not an audit — the one workflow that loads everything). One section per brand file, every value sourced from its file, true-size demonstrations over descriptions, flags float to the top. The book must pass its own /petals check.",
          "blocks": []
        },
        {
          "heading": "Fit",
          "text": "Closes the review loop that extraction opens: init produces .brand/, the book renders it back for human sign-off, check enforces it. The book is also the exemplar source — the show-don't-tell layer the rules alone can't carry.",
          "blocks": []
        },
        {
          "heading": "Impact",
          "text": "Brand values are reviewable in a browser without reading markdown tables. The book carries generation metadata and a source fingerprint so staleness is self-evident.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "Every --pp-* colour in the book equals colors.md: a property colors.md declares carries its declared value, and any other uses a hex colors.md documents",
          "method": "code",
          "who": null,
          "evidence": "tests/book/colors.spec.sh",
          "reads": [
            ".brand/"
          ],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c2",
          "claim": "The book's Google Fonts import and its --font-heading, --font-body and --font-code equal typography.md's",
          "method": "code",
          "who": null,
          "evidence": "tests/book/fonts.spec.sh",
          "reads": [
            ".brand/"
          ],
          "state": "claimed",
          "stamp": "51ced708a6c785",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "The book carries a source-fingerprint meta tag equal to sha256 over the canonical .brand/ sources, so a stale book is detectable",
          "method": "code",
          "who": null,
          "evidence": "tests/book/fingerprint.spec.sh",
          "reads": [
            ".brand/"
          ],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c4",
          "claim": "Every [FLAG: ...] in the brand sources is surfaced in the book before its first section",
          "method": "code",
          "who": null,
          "evidence": "tests/book/flags.spec.sh",
          "reads": [
            ".brand/"
          ],
          "state": "claimed",
          "stamp": "784568909f4283",
          "principal": "cli"
        }
      ],
      "needs": [
        "brand-extraction",
        "ground"
      ],
      "children": [],
      "for": [
        "brand-operator",
        "shipping-developer"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/brand-book.tend.html) by `loop migrate`",
        "2026-11-05 The book is rendered by the agent from .brand/ on demand, following the structure contract in book-guide.md — petals ships no build pipeline. — The agent already reads every brand file natively; a rendering job needs a structure contract, not a runtime. The book must carry the human-facing half of the brand (voice, identity, flags), which tokens alone cannot.",
        "2026-11-05 cli: tend2 migration: 5 claimed (human) checks moved to waiting on the owner; the v1 audit passes were never re-earned",
        "2026-11-05 cli: the five (human) checks were mechanical comparisons, so they are now four (code) checks with tests in tests/book/; the hardcoded font names in the old claims were stale (the brand body face is Source Sans 3), so the claims point at typography.md instead",
        "2026-11-05 cli: c1 and c3 fail on master's committed .brand/, an old copy: its colors.md declares --pp-tend #B96A4F while its product table says #D97757, and the book has no source fingerprint; plotplot v1.9.0 is consistent (#98D98D in both), so ground's fetch of v1.9.0 plus a regenerated book is the fix"
      ],
      "releases": null,
      "release": null,
      "state": "open",
      "proof": {
        "from": [
          "brand-book"
        ],
        "pass": 0,
        "claimed": 2,
        "fail": 0,
        "human": 0,
        "open": 2
      },
      "capture": null
    },
    {
      "id": "brand-check",
      "kind": "loop",
      "title": "Brand Check",
      "dek": "/petals check [file] audits agent-generated UI against .brand/ rules. /petals voice <text> checks copy against voice guidelines. Both report specific, actionable violations. This is the seatbelt — ambient context (from brand-extraction) is the steering wheel.",
      "narrative": [
        {
          "heading": null,
          "text": "Even the best agent misreads a brand file occasionally. Or someone copies a component from a different project. Or a human edits agent output and introduces a hardcoded color. Check catches what slips through — before it reaches review. Without it, every violation is caught by a human who should be reviewing architecture, not hex codes.",
          "blocks": []
        },
        {
          "heading": "Leo opens the PR at 10am",
          "text": "The diff is clean. A new settings page, agent-generated. Layout is right. Data flow is correct. Leo starts scanning the rendered output and stops at the header. That blue is wrong. It is close — a half-shade off — but it is not the brand primary. Five minutes later, same story in the copy: \"leverage our platform to synergize.\" Two forbidden terms on a single card. The agent wrote the code. Nobody checked the output before it hit the PR.\n\nLeo runs `/petals check src/pages/Settings.tsx`. The agent reads `.brand/colors.md` — just the palette, nothing else. Reports `#3B82F6` at line 42: not in palette. Suggests `#2F99A4`. Then flags \"leverage\" and \"synergize\" in the copy at line 78. Two errors. Zero architecture problems missed.\n\nThis shift — from human hex-code reviewer to human architecture reviewer — is what check delivers. The agent writes the code. The agent checks the code. Leo reviews architecture. That is the right split.",
          "blocks": []
        },
        {
          "heading": "What check audits",
          "text": "Five dimensions. Colors: every hex value in the target file resolves against the palette in `.brand/colors.md`, and every resolvable text/background pair is measured against the contrast pairings — a palette color used illegibly is an error too. Typography: every `font-family` declaration checks against the hierarchy in `.brand/typography.md` — headings use the heading font, body uses the body font. A swapped weight is an error. Layout: every padding, margin, container, and breakpoint checks against the scale and rules in `.brand/layout.md`. 13px is not 12px, but it might be deliberate — layout violations are warnings, not errors. Surface: radius, borders, shadows, and motion check against the tokens in `.brand/components.md` — a bounce ease or a pure-black shadow is flagged. Voice: every sentence scans against the forbidden terms, terminology, and casing rules in `.brand/voice.md`. \"Leverage\" and \"synergize\" are errors, with suggested alternatives.\n\nThe taxonomy is explicit. Errors require a fix. Warnings suggest one. The agent never leaves interpretation to the human — it names the violation, cites the rule, and offers the correction.",
          "blocks": []
        },
        {
          "heading": "The right file for the right question",
          "text": "Check loads only what it needs. A color-only audit reads `.brand/colors.md` — not the full DESIGN.md, not voice.md, not typography.md. Ten kilobytes of context instead of fifty. Progressive disclosure keeps token cost proportional to the audit. If the file has no text content, voice.md never loads. If it has no CSS, typography.md stays on disk.\n\nThis matters because agents are cost-sensitive. If check burned fifty thousand tokens on every invocation, agents would avoid calling it. At ten thousand tokens for a focused audit, the cost is smaller than the fix it catches. That is the threshold: cheaper to run than to fix in review.",
          "blocks": []
        },
        {
          "heading": "The seatbelt, not the steering wheel",
          "text": "[Brand Extraction](brand-extraction.tend.html) creates the brand context agents read at generation time. [Brand Distribution](brand-distribution.tend.html) gets that context into every project. Both are prevention — the steering wheel, keeping the agent on course before it writes a single line.\n\nCheck is detection. It catches what slips through — a misread file, a copied component from another project, a human edit that introduces a hardcoded hex. It is the seatbelt: you hope you never need it, but when you do, the difference is a bruise versus going through the windshield.\n\nThe goal is not to make check busy. The goal is to make every check return zero errors — and to catch the ones that would have reached human review otherwise. Over a two-week period, violations trend toward zero not because agents stopped making mistakes, but because check caught them before they shipped.",
          "blocks": []
        },
        {
          "heading": "Three lines of defense",
          "text": "The skill's auto-trigger is generation-time — the brand arrives before the first line is written. The Guardrails recipes in SKILL.md add the other two moments: an edit-time hook that runs the deterministic half of the color audit (hex literals against the palette, no agent in the loop) on every edited UI file, and a merge-time CI job that runs the full five-dimension check on a pull request's changed files. Generation, edit, merge. Check stops being a command someone remembers and becomes a property of the project.",
          "blocks": []
        },
        {
          "heading": "One family, many products",
          "text": "The brand may be a family: an umbrella (plotplot) whose products each claim one accent. In a product context the check knows whose accent is whose — tend's clay in petals UI is a warning by name, and an off-palette color near a product accent is suggested with its owner named. The product's own accent passes without comment. Family palette, product boundaries.",
          "blocks": []
        },
        {
          "heading": "Where",
          "text": "petals/SKILL.md (check and voice subcommands). petals/references/color-audit-guide.md. petals/references/voice-guide.md. Reads from .brand/colors.md, .brand/typography.md, .brand/layout.md, .brand/components.md, .brand/voice.md.",
          "blocks": []
        },
        {
          "heading": "How",
          "text": "The agent reads the relevant .brand/ file for each check dimension. Scans the target for violations: hex patterns and contrast pairings against colors.md, font-family against the typography spec, spacing/containers/breakpoints against layout.md, radius/shadow/motion against components.md, forbidden terms and casing against voice rules. Errors (must fix) vs warnings (suggest fix). Progressive disclosure: only loads the .brand/ file relevant to what it's checking — a color-only check reads colors.md, not the full DESIGN.md.",
          "blocks": []
        },
        {
          "heading": "Fit",
          "text": "The verify-phase safety net. Extraction creates brand context agents read at generation time. Distribution gets it into projects. Check is the last line — it audits output against the same .brand/ files the agent already read.",
          "blocks": []
        },
        {
          "heading": "Impact",
          "text": "Over a two-week period, PRs with agent-generated output have zero violations that check would catch. Color mismatches, font deviations, spacing outside scale, and forbidden terms trend to zero. The human's review shifts from 'is this our blue?' to 'is this the right abstraction?'",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "/petals check <file> reports every hardcoded hex not in the palette as an error with a suggested palette alternative. Reports zero errors when all colors are in palette.",
          "method": "code",
          "who": null,
          "evidence": "tests/check.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/check/",
            "test/fixtures/brand-plotplot-v2.0.0/"
          ],
          "state": "pass",
          "stamp": "16bb1133f61745",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "/petals check <file> reports layout values outside the .brand/ scale as warnings (not errors) with closest scale value suggestions.",
          "method": "code",
          "who": null,
          "evidence": "tests/check.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/check/",
            "test/fixtures/brand-plotplot-v2.0.0/"
          ],
          "state": "pass",
          "stamp": "82989083f61745",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "petals check names each forbidden term in copy with the words to use in its place, and copy without one passes",
          "method": "code",
          "who": null,
          "evidence": "tests/check.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "f12632d72945e6",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "/petals check <file> does not flag hex values inside data URIs, base64 strings, or URLs as hardcoded colors.",
          "method": "code",
          "who": null,
          "evidence": "tests/anchors.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "65d67859d2914a",
          "principal": "cli"
        },
        {
          "id": "c5",
          "claim": "/petals check on a project with no .brand/ directory reports a clear setup instruction ('no brand at <folder>. Run /petals init first.') and exits 3, which is never a pass.",
          "method": "code",
          "who": null,
          "evidence": "tests/judged-by.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "a4b2da054be181",
          "principal": "cli"
        },
        {
          "id": "c6",
          "claim": "petals needs Python and its standard library, nothing to install",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "771787c58d440d",
          "principal": "cli"
        },
        {
          "id": "c7",
          "claim": "/petals check catches brand violations that would otherwise reach PR review - color audit (c001) and voice audit (c004) detect 100% of seeded violations in test fixtures, confirming the why claim that violations trend to zero before human review.",
          "method": "code",
          "who": null,
          "evidence": "tests/check.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/check/",
            "test/fixtures/brand-plotplot-v2.0.0/"
          ],
          "state": "pass",
          "stamp": "e7d1f4b3f61745",
          "principal": "cli"
        },
        {
          "id": "c8",
          "claim": "A deterministic engine (petals check) covers the pure-math dimensions — palette hexes with nearest match, contrast pairs, layout scale, breakpoints, radius/easing/shadow tokens, voice terms and casing — with zero agent tokens, in the documented report format. The agent covers typography and tone.",
          "method": "code",
          "who": null,
          "evidence": "tests/check.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/check/",
            "test/fixtures/brand-plotplot-v2.0.0/"
          ],
          "state": "pass",
          "stamp": "7655a243f61745",
          "principal": "cli"
        },
        {
          "id": "c9",
          "claim": "In a product context, the check warns by name when another product's accent appears literally in the product's UI, and names the owning product when an off-palette color's nearest match is a product accent. The product's own accent passes silently.",
          "method": "code",
          "who": null,
          "evidence": "tests/check.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/check/",
            "test/fixtures/brand-plotplot-v2.0.0/"
          ],
          "state": "pass",
          "stamp": "b3fec053f61745",
          "principal": "cli"
        },
        {
          "id": "c10",
          "claim": "SKILL.md stays at most 900 words because the agent loads all of it on every activation, every path it names exists, and every reference is reachable from it",
          "method": "code",
          "who": null,
          "evidence": "tests/skill-size.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "2b1cee77d3215a",
          "principal": "cli"
        },
        {
          "id": "c11",
          "claim": "The check judges the accessibility a page's source shows, each rule an error in every stage: an image without alt, a field without a label, a button without a name, focus removed with no :focus-visible style, zoom blocked, a clickable div; each accepted form beside them stays quiet",
          "method": "code",
          "who": null,
          "evidence": "tests/access.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "0cad6932855555",
          "principal": "cli"
        },
        {
          "id": "c12",
          "claim": "Page colours written as oklch(), oklab(), rgb() or hsl() are judged like hex, on the palette and in contrast pairs; a colour outside sRGB gets its own message, and the oklch conversion is the one petals system uses (issue #42)",
          "method": "code",
          "who": null,
          "evidence": "tests/colour-notations.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "07b4513ae8ffc4",
          "principal": "cli"
        },
        {
          "id": "c13",
          "claim": "In an HTML page, a <script> block is program data: its colours and object literals are not judged, while style blocks, style attributes and all-script files (.tsx) stay judged (issue #74)",
          "method": "code",
          "who": null,
          "evidence": "tests/script-scope.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "eb071ec6b226c2",
          "principal": "cli"
        },
        {
          "id": "c14",
          "claim": "A stylesheet kept in a script's template string is judged as CSS, a value the script fills in is not guessed, and petals gate judges a .ts, .js or .mjs file that holds one (issue #102)",
          "method": "code",
          "who": null,
          "evidence": "tests/gate.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "401e22e94b516c",
          "principal": "cli"
        },
        {
          "id": "c15",
          "claim": "The edit-time hook, run as the guide prints it, hands findings to the agent, says when petals could not judge a page, and is silent on a clean one (issue #105)",
          "method": "code",
          "who": null,
          "evidence": "tests/edit-hook.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "dbf5661df55b33",
          "principal": "cli"
        }
      ],
      "needs": [
        "ground"
      ],
      "children": [],
      "for": [
        "shipping-developer",
        "ai-agent"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/brand-check.tend.html) by `loop migrate`",
        "2026-11-05 v1 steps collapsed; history in git",
        "2026-11-05 Check reads .brand/ files by name. It does not validate the format. Missing files are reported as setup issues, not violations. — Format validation is extraction's job. Check works with whatever valid .brand/ exists.",
        "2026-11-05 All spacing violations are warnings (suggestions). Colors, typography, and voice violations are errors (must fix). The distinction: errors block a clean check result; warnings are advisory. — Spacing deviations are often intentional micro-adjustments. Hard color/font/voice rules should never be broken.",
        "2026-11-05 Check reads only the .brand/ sections relevant to the violations being checked — progressive disclosure, not loading everything at once. — Context budget is precious. A color-only check should not burn tokens loading typography rules or voice guides.",
        "2026-11-05 v1: enabled by #brand-distribution (same v1 user-journey edge, recorded on this side too)",
        "2026-11-05 v1: enabled by #brand-extraction (same v1 user-journey edge, recorded on this side too)",
        "2026-11-05 cli: tend2 migration: claimed checks reopened where the evidence is a document or a script that is not a test, or a file not on master; only checks backed by tests/check.spec.sh were re-earned",
        "2026-11-11 cli: added an accessibility dimension (owner's yes, 2026-11-11) with six source-level rules, each of which locks a real person out when broken. Rules that need a rendered page (target size, reflow) stay out. The first push of the reuse rule failed on Linux because gawk warns at an escaped quote in a regex bracket; shellcheck.spec now forbids it",
        "2026-11-11 cli: #42: colours in oklch, oklab, rgb and hsl are now judged; modern stacks write every token that way, so before this the colour dimension saw nothing on them. A shadow tint the brand names in Shadow Recipes is on-brand inside a shadow only. rgba(0,0,0,…) shadows now fail like #000 does",
        "2026-11-11 cli: #74, reported by plotplot: after #42, plotplot.ai's garden film failed on canvas gradient stops (rgba(0,0,0,0.34)) inside a <script>. In markup files the CSS rules now skip script blocks; plotplot.ai goes from 5 false errors to PASS against v1.15.1",
        "2026-12-25 cli: six open checks named a guide or a folder, so nothing could prove them (issue #99). Off the map: which face is used for what is the agent's judgment (references/check.md); which files a check reads, and one file per kind of rule, is how it is built and nobody would notice it change; the guardrail recipes are held by the edit-hook and gate checks. Speed is gone as a check, because a time limit fails on a busy machine: 107 pages of three real projects took 6.4 seconds on 2026-12-25"
      ],
      "releases": null,
      "release": null,
      "state": "done",
      "proof": {
        "from": [
          "brand-check"
        ],
        "pass": 15,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "brand-distribution",
      "kind": "loop",
      "title": "Brand Distribution",
      "dek": "/petals init --from <repo-url> connects a project to a central brand repository. /petals update syncs with new versions. Automatic drift detection warns when the central brand has moved ahead. Project overrides survive updates.",
      "narrative": [
        {
          "heading": null,
          "text": "When the brand changes, every project has a fossilized copy. Three different brand versions exist across the org within months. New projects start by copy-pasting a colors.ts from another repo and hoping it's current. Distribution makes the brand as easy to get as git pull — one command, always current, never drifts silently.\n\nMaria pushes the new brand to the central repo. Tags `v1.3.0`. Done.\n\nThree days later, she opens a session on the dashboard project. Before she types a word, the agent reports: *Brand drift detected. Local: v1.2.0. Central: v1.3.0.* The dashboard has a seasonal campaign override — a gold palette for the holiday push. She runs `/petals update`. The primary color updates to the new teal. The gold palette stays. The heading font updates. Nothing breaks.\n\nThis is distribution: the brand travels, not a chat message.",
          "blocks": []
        },
        {
          "heading": "One command wires a project to the brand",
          "text": "`/petals init --from github.com/org/brand` pulls `.brand/` into the project. The agent reads it without being told. No hex codes in the prompt. No brand context pasted into the message. A developer joining the project — someone who has never heard of petals — opens a session, types \"build a contact page,\" and the agent produces output in the correct palette, the correct font, the correct voice. They don't know why. They don't need to.\n\nUnder the hood, the fetch strategy selects itself. If git and SSH are available, a shallow clone grabs `.brand/` and nothing else — fast, authenticated, no token to manage. If only `GITHUB_TOKEN` is set, the API fetches the directory contents over HTTPS. If neither, and the repo is public, raw.githubusercontent.com delivers the files. Three strategies, zero configuration. Petals reads the environment and picks the one that works.\n\nThe result lands in `.brand/` — a cache, not source code. It is immediately gitignored. The project never commits the brand; it commits `.petalsrc`, which records the source URL, the version tag, and the override map. The brand lives in the central repo. The project knows where to find it.",
          "blocks": []
        },
        {
          "heading": "Drift is detected, not announced",
          "text": "When the central brand tags a new version, nobody Slacks anyone. Nobody files a ticket. Nobody pastes the hex codes into a shared document and hopes.\n\nThe next agent session on each connected project runs `/petals check` — a comparison of `.petalsrc`'s `version` field against the central repo's latest tag. The comparison costs one API call. If they match, nothing happens. If they differ, the agent reports the gap: both version numbers, the tag date, a summary of what changed. No noise when there is no drift. No silence when there is.\n\nThe brand operator never has to remember which projects are connected or what version they are on. The infrastructure remembers. The agent surfaces drift at the moment it matters — when someone is about to do work that should use the current brand.",
          "blocks": []
        },
        {
          "heading": "Overrides survive. Everything else updates.",
          "text": "Some projects need to diverge. A campaign page uses a seasonal palette for six weeks. An experimental feature tests a new type scale. A regional variant swaps the primary typeface for a CJK font.\n\n`.petalsrc` records overrides as a flat map: `colors.primary: '#GOLD'`, `typography.heading: null`. When `/petals update` runs, explicitly set values survive — the gold stays gold. Null-inherited values update to the central's current — the heading font moves forward with the brand. The merge is deterministic, visible in `.petalsrc`, and reversible by clearing an override.\n\nThis is the critical distinction. Without it, overrides create frozen projects — the campaign page never gets the new primary color because updating would destroy the gold. With it, the project moves with the brand on everything it hasn't intentionally changed. The override map is the contract between what the project controls and what the brand controls.",
          "blocks": []
        },
        {
          "heading": "Connecting to a family",
          "text": "A central brand may carry products/. When a project connects, it declares which product it is — `.petalsrc` records `product: petals` alongside source and version — or none, to live on the umbrella alone. From then on the check, the book, and the tokens resolve against that context, updates carry both layers, and project overrides still win. One central family, each project knowing its own name.",
          "blocks": []
        },
        {
          "heading": "What an update owes you",
          "text": "An update that lands silently is half an update. After the merge applies and the version bumps, the workflow regenerates the machine views — tokens.css and tokens.json are derived artifacts, so they move with the markdown — and then reports the blast radius: every file the new brand version flags that the old one did not. \"Updated to v1.3.0, three files now carry violations introduced by this update\" is actionable; a silent sync that leaves the campaign page in last year's palette is how drift started in the first place. A clean update says so in one line.",
          "blocks": []
        },
        {
          "heading": "The loop closes",
          "text": "[Brand Extraction](brand-extraction.tend.html) creates the intelligence layer once — a `.brand/` directory from a PDF, a design-tool export, a folder of assets. [Brand Check](brand-check.tend.html) catches what slips through — hardcoded colors, wrong fonts, off-brand voice — before it reaches review.\n\nDistribution sits between them. Extraction without distribution is a beautiful artifact that lives in one repo. Check without distribution catches drift on one project and leaves the other five oblivious. Distribution makes extraction useful beyond its birthplace and gives check something to verify against — a canonical source, kept current across every project where agents do work.\n\nThe central brand repo is just a git repository. `.brand/` at the root. Semantic version tags. Any project, any developer, any agent session — one command connects them to the same brand truth. No server. No database. No login page. Just files, git, and the skill that wires them together.",
          "blocks": []
        },
        {
          "heading": "Media",
          "text": "<svg viewBox=\"0 0 120 80\" xmlns=\"http://www.w3.org/2000/svg\">\n  <rect class=\"tc-bg tc-frame\" x=\"42\" y=\"20\" width=\"36\" height=\"28\" rx=\"4\"/>\n  <text x=\"60\" y=\"33\" text-anchor=\"middle\" font-size=\"5\" font-weight=\"700\" font-family=\"system-ui\" class=\"tc-fg\">.brand/</text>\n  <text x=\"60\" y=\"40\" text-anchor=\"middle\" font-size=\"3.8\" font-family=\"ui-monospace,monospace\" class=\"tc-la\">v1.3.0</text>\n  <line class=\"tc-ln\" x1=\"60\" y1=\"24\" x2=\"23\" y2=\"8\"/>\n  <circle class=\"tc-ac-dot\" cx=\"21\" cy=\"8\" r=\"4\"/>\n  <line class=\"tc-ln\" x1=\"60\" y1=\"24\" x2=\"97\" y2=\"8\"/>\n  <circle class=\"tc-ac-dot\" cx=\"99\" cy=\"8\" r=\"4\"/>\n  <line class=\"tc-ln\" x1=\"56\" y1=\"38\" x2=\"10\" y2=\"38\"/>\n  <circle class=\"tc-ac-dot\" cx=\"8\" cy=\"38\" r=\"4\"/>\n  <line class=\"tc-ln-dashed\" x1=\"56\" y1=\"42\" x2=\"23\" y2=\"68\"/>\n  <circle class=\"tc-drift-dot\" cx=\"21\" cy=\"70\" r=\"4\"/>\n  <text x=\"21\" y=\"76\" text-anchor=\"middle\" font-size=\"3.2\" font-family=\"ui-monospace,monospace\" class=\"tc-drift\">v1.2.0</text>\n  <line class=\"tc-ln\" x1=\"60\" y1=\"46\" x2=\"60\" y2=\"70\"/>\n  <circle class=\"tc-ac-dot\" cx=\"60\" cy=\"72\" r=\"4\"/>\n  <line class=\"tc-ln\" x1=\"64\" y1=\"42\" x2=\"97\" y2=\"68\"/>\n  <circle class=\"tc-ac-dot\" cx=\"99\" cy=\"70\" r=\"4\"/>\n</svg>\n^caption: A central brand repository hub with six project nodes connected by lines — one project shows a drift indicator with an older version tag, while the hub carries v1.3.0",
          "blocks": []
        },
        {
          "heading": "Where",
          "text": "petals/lib/petals/fetch.py (a folder, or a shallow git clone). petals/SKILL.md (init --from and update subcommand surfaces). .petalsrc (generated per-project config: source, version, overrides).",
          "blocks": []
        },
        {
          "heading": "How",
          "text": "A folder is copied; any other address is a shallow git clone, with GITHUB_TOKEN from the environment when it is set. .brand/ is gitignored — a cache, not source code. .petalsrc records source, version, and optional overrides. Drift detection compares local version against central's latest tag. Overrides merge: set values win, null inherits from central. After applying an update: regenerate the derived machine views (tokens.css / tokens.json) and report the blast radius - files newly flagged under the new version, or an explicit clean line. Family brands: .petalsrc records the project's product context; fetch carries umbrella + layers.",
          "blocks": []
        },
        {
          "heading": "Fit",
          "text": "Distribution makes extraction useful beyond one project. Extraction creates the brand intelligence layer once. Distribution gets it everywhere. They share the .brand/ format contract — distribution works on any valid .brand/ regardless of how it was created.",
          "blocks": []
        },
        {
          "heading": "Impact",
          "text": "Six projects are connected. The central brand tags v1.3.0. Next agent session on each project detects the drift. Four update immediately. Two with campaign overrides update without losing their seasonal palette. Zero projects still silently using v1.2.0 two weeks later. A developer joining any project runs one command and their first agent session produces on-brand output.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "/petals init --from <repo-url> fetches .brand/ and populates it locally with all expected files matching the source.",
          "method": "code",
          "who": null,
          "evidence": "tests/fetch-brand.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "5636e47efc7377",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "A fetch never overwrites a brand file the project commits: a tracked file under the target survives byte for byte and is named on stderr, while untracked cached files are replaced",
          "method": "code",
          "who": null,
          "evidence": "tests/fetch-keeps-tracked.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "733b7ff2504f6d",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "When local .brand/ is behind the central repo's latest tag, /petals check (or a dedicated drift subcommand) reports the version gap with both version numbers.",
          "method": "code",
          "who": null,
          "evidence": "tests/drift.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "03ac0c3227eec9",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "/petals update pulls the latest .brand/ while preserving project-level overrides. Values explicitly set in .petalsrc survive; null-inherited values update to central's current.",
          "method": "code",
          "who": null,
          "evidence": "tests/update-overrides.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "9e208f6a99b141",
          "principal": "cli"
        },
        {
          "id": "c5",
          "claim": "Fetching from a repo without .brand/ produces a clear error and does not modify local state.",
          "method": "code",
          "who": null,
          "evidence": "tests/fetch-brand.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "c927e67efc7377",
          "principal": "cli"
        },
        {
          "id": "c6",
          "claim": "When the source repo is unreachable (deleted, private without access), the local .brand/ is preserved unchanged and the error message clearly explains the connection failure.",
          "method": "code",
          "who": null,
          "evidence": "tests/drift.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "7f8d2d6227eec9",
          "principal": "cli"
        },
        {
          "id": "c7",
          "claim": "A git source is fetched as a shallow clone of its latest version tag, or of the ref asked for, whole, with every file the brand has (issue #12)",
          "method": "code",
          "who": null,
          "evidence": "tests/fetch-keeps-tracked.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "16e654b2504f6d",
          "principal": "cli"
        },
        {
          "id": "c8",
          "claim": "The drift detection mechanism (petals drift) correctly identifies brand version mismatches across all four states - current, drift (local behind), ahead, and unreachable - each producing the correct exit code and JSON output, confirming the why claim that drift is detected before someone ships the wrong blue.",
          "method": "code",
          "who": null,
          "evidence": "tests/drift.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "bc9d2e9227eec9",
          "principal": "cli"
        },
        {
          "id": "c9",
          "claim": "The fetch + override roundtrip works end-to-end - fetching from the central repo, applying project overrides, and preserving local divergence while syncing structural updates - confirming the impact claim of zero-human-propagation: one push, N projects sync, zero chat messages.",
          "method": "code",
          "who": null,
          "evidence": "tests/update-overrides.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "889798fa99b141",
          "principal": "cli"
        },
        {
          "id": "c10",
          "claim": "An agent that follows the guide for init --from asks before it replaces a brand, records source and version in a .petalsrc that petals reads, and keeps the cached brand out of git; after an update it derives the tokens and says which pages now fail",
          "method": "agent",
          "who": null,
          "evidence": "tests/update/rubric.md",
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c11",
          "claim": "An override reaches every file a page builder reads, so DESIGN.md never states a colour or a face the project replaced",
          "method": "code",
          "who": null,
          "evidence": "tests/overrides.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "f051b3aa54f11e",
          "principal": "cli"
        },
        {
          "id": "c12",
          "claim": "A fetch over a brand that git tracks says the folder holds part of two brands, names the files and gives the way out",
          "method": "code",
          "who": null,
          "evidence": "tests/fetch-keeps-tracked.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "53835e72504f6d",
          "principal": "cli"
        }
      ],
      "needs": [
        "ground"
      ],
      "children": [],
      "for": [
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/brand-distribution.tend.html) by `loop migrate`",
        "2026-11-05 v1 steps collapsed; history in git",
        "2026-11-05 Distribution works on any valid .brand/ directory, not just one created by brand-extraction. The format contract (file names, structure) is defined by extraction's templates. — Distribution should not depend on extraction having run. Hand-crafted .brand/ directories should work.",
        "2026-11-05 Auth for private repos uses the developer's existing credentials (GITHUB_TOKEN or SSH keys). Petal does not manage credentials. If neither is available and the repo is private, the error explains which credential is needed. — Credential management is a solved problem. Petal rides on existing infrastructure.",
        "2026-11-05 v1: enabled #brand-check (user-journey edge — v2 `## Needs` is dependency-only; not migrated as a graph edge)",
        "2026-11-05 v1: enabled by #brand-extraction (same v1 user-journey edge, recorded on this side too)",
        "2026-11-05 cli: tend2 migration: claimed checks reopened where the evidence is a document or a script that is not a test, or a file not on master; only checks backed by tests/check.spec.sh were re-earned",
        "2026-11-05 cli: c9's evidence was a sentence that nothing can verify; it now names tests/fetch-brand.spec.sh, which lands with the release work",
        "2026-11-05 cli: c3 and c9 were stamped against specs that do not test them (overrides surviving an update depend on #11; no script writes .petalsrc); each now names its own spec. c1, c2, c6 and c10 gained the assertions their claims need",
        "2026-11-11 cli: fetching the umbrella at v1.15.0 overwrote petals' committed product layer (issue #27). Every strategy now fetches into a staging folder and one place step copies it in, skipping tracked files",
        "2026-12-24 cli: 2026-12-24: a brand is fetched with git or from a folder; the API and raw fallbacks are gone (docs/decisions.md, D-10). They were untested and one brought an incomplete brand (issue #12)",
        "2026-12-25 cli: five open checks named a guide or a spec that does not exist (issue #99). What the agent does by the guide is one judged check now. \"No server, no database\" is off the map: nothing in the package could become one unseen, since the unit tests name the few modules that touch the network"
      ],
      "releases": null,
      "release": null,
      "state": "open",
      "proof": {
        "from": [
          "brand-distribution"
        ],
        "pass": 11,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 1
      },
      "capture": null
    },
    {
      "id": "brand-extraction",
      "kind": "loop",
      "title": "Brand Extraction",
      "dek": "/petals init <folder | url> reads brand assets using the agent's native capabilities and produces two things: a complete .brand/ directory of agent-readable brand files, and the SKILL.md that makes those files actionable at generation time — so agents read, apply, and enforce brand rules before any code or copy reaches human review. Accepts a local folder (PDFs, images, markdown, JSON, CSS) or a URL (website — extracts computed CSS values, font stacks, page copy, and assets via Playwright MCP and WebFetch).",
      "narrative": [
        {
          "heading": null,
          "text": "The brand team's 40-page PDF is beautiful. It means nothing to an agent. Today, an agent opening a session picks the framework's default blue, uses Inter because it shipped with the template, and writes copy that sounds like every other SaaS landing page. The gap is twofold: the brand isn't agent-readable (no structured files), and even if it were, the agent doesn't know it exists or how to use it (no behavioral contract). Extraction solves both — it translates the brand into files agents can read, and wraps them in a skill that tells the agent when and how to use them.",
          "blocks": []
        },
        {
          "heading": "Maria opens the attachment. Six projects are still using the old blue.",
          "text": "The brand team's email lands at 9:47am. Attached: a 40-page PDF brand guide (v2.3), a folder of logo SVGs in six color variants, and a forwarded chat message from the design director: \"Primary is #FF4D00 now, not #E7000B. Please update everywhere.\" Maria is the bridge between a beautiful PDF and an agent's empty context window. Four projects to update. Zero desire to manually type 47 hex codes, guess which weight of Raleway is the heading weight, or message every team with instructions they skim once and forget.\n\nShe drops the PDF, the SVGs, and the designer's README into a folder called `brand-assets/`. Then she runs one command:\n\n```\n/petals init brand-assets/\n```\n\nThe agent reads each asset with its best native capability. Vision for the PDF. Direct parsing for the JSON palette the designer included. Natural-language reading for the voice guidelines in the README. Byte-for-byte copy for the SVGs. Two things appear in the project: a `.brand/` directory with five structured files, and a `SKILL.md` that tells every future agent session how to use them.\n\nMaria opens `colors.md`. The primary field reads `#FF4D00`. Not `#E7000B`. She opens `typography.md`. Raleway Bold at 48px for headings, Open Sans Regular at 16px for body — verbatim from the PDF. She diffs the asset folder against the source: byte-identical. She commits. The next agent session in this project picks up the brand automatically. She never pasted a hex code.",
          "blocks": [
            {
              "lang": null,
              "body": "/petals init brand-assets/"
            }
          ]
        },
        {
          "heading": "One command produces two things: the files and the contract.",
          "text": "Extraction is not a parser. It is not a scraper. It is a skill — a structured process the agent follows to read brand assets, synthesize the output, and flag ambiguity rather than paper over it.\n\nThe pipeline is five stages, not a parse-and-dump: \n\n<svg viewBox=\"0 0 1333 140\" xmlns=\"http://www.w3.org/2000/svg\"><defs><marker id=\"tend-arrow\" markerWidth=\"7\" markerHeight=\"7\" refX=\"6\" refY=\"3\" orient=\"auto\" markerUnits=\"userSpaceOnUse\"><path d=\"M0,0 L0,6 L6,3 z\" fill=\"var(--text-muted)\"/></marker></defs><polyline points=\"303,70 331,70 359,70\" fill=\"none\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\" marker-end=\"url(#tend-arrow)\"/><text x=\"331\" y=\"66\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"9\" text-anchor=\"middle\" fill=\"var(--text-muted)\">vision / parse / read</text><polyline points=\"586,70 614,70 642,70\" fill=\"none\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\" marker-end=\"url(#tend-arrow)\"/><polyline points=\"818,50 871,36 899,36\" fill=\"none\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\" marker-end=\"url(#tend-arrow)\"/><text x=\"871\" y=\"32\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"9\" text-anchor=\"middle\" fill=\"var(--text-muted)\">missing hex?</text><polyline points=\"818,90 871,104 932,104\" fill=\"none\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\" marker-end=\"url(#tend-arrow)\"/><text x=\"871\" y=\"100\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"9\" text-anchor=\"middle\" fill=\"var(--text-muted)\">behavioral wrapper</text><polyline points=\"1113,36 1141,36 1169,36\" fill=\"none\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\" marker-end=\"url(#tend-arrow)\"/><text x=\"1141\" y=\"32\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"9\" text-anchor=\"middle\" fill=\"var(--text-muted)\">explicit only</text><rect x=\"16\" y=\"50\" width=\"287\" height=\"40\" rx=\"4\" fill=\"var(--bg-2)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/><text x=\"160\" y=\"74\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"11\" text-anchor=\"middle\" fill=\"var(--text)\">Source folder (PDF, SVG, JSON, README)</text><rect x=\"359\" y=\"50\" width=\"227\" height=\"40\" rx=\"4\" fill=\"var(--bg-2)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/><text x=\"473\" y=\"74\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"11\" text-anchor=\"middle\" fill=\"var(--text)\">Read with native capabilities</text><rect x=\"642\" y=\"50\" width=\"201\" height=\"40\" rx=\"4\" fill=\"var(--bg-2)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/><text x=\"743\" y=\"74\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"11\" text-anchor=\"middle\" fill=\"var(--text)\">Synthesize into templates</text><rect x=\"899\" y=\"16\" width=\"214\" height=\"40\" rx=\"4\" fill=\"var(--bg-2)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/><text x=\"1006\" y=\"40\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"11\" text-anchor=\"middle\" fill=\"var(--text)\">Flag ambiguity, never guess</text><rect x=\"932\" y=\"84\" width=\"148\" height=\"40\" rx=\"4\" fill=\"var(--accent)\"/><text x=\"1006\" y=\"108\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"11\" text-anchor=\"middle\" fill=\"var(--surface)\">SKILL.md contract</text><rect x=\"1169\" y=\"16\" width=\"148\" height=\"40\" rx=\"4\" fill=\"var(--accent)\"/><text x=\"1243\" y=\"40\" font-family=\"'IBM Plex Mono', ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace\" font-size=\"11\" text-anchor=\"middle\" fill=\"var(--surface)\">.brand/ directory</text></svg>\n^caption: One command, five stages: read each asset natively, synthesize into the standard templates, flag what's ambiguous instead of guessing, and emit the .brand/ files alongside the SKILL.md that makes them actionable.\n\n\n\nThe `.brand/` directory is the intelligence layer. Five files: `DESIGN.md` (the full design system, following the open 9-section DESIGN.md format), `colors.md` (every explicit hex value with its semantic role), `typography.md` (font families, weights, sizes, and hierarchy), `voice.md` (tone rules, forbidden terms with before/after examples, copy patterns), and `identity.md` (brand name, tagline, and metadata — or \"not specified\" when the source is silent). An `assets/` subdirectory holds the original files, byte for byte.\n\n`SKILL.md` is the behavioral contract. It auto-triggers when an agent opens a session with creative work on the stack. It instructs the agent to read the relevant `.brand/` files before generating any code or copy, and to apply those rules at generation time — not as a post-hoc lint pass. The agent treats the brand the way it treats a tsconfig: ambient infrastructure, present by default, correct without being asked.",
          "blocks": []
        },
        {
          "heading": "What extraction refuses to do.",
          "text": "Petals never infers a hex code from a color name. If the source says \"Primary: Teal\" without stating `#2F99A4`, extraction flags it as missing — not guessed, not approximated, not sampled from a swatch image. The same discipline applies to typography: \"Body: Open Sans\" without a weight prompts a flag asking for clarification. Voice guidelines without before/after examples get flagged. Extraction errs on the side of explicit over complete. A `.brand/` with three fully specified files and two flags that say \"ask a human\" is more useful than five files full of guesswork.\n\nWhen the source folder is empty, extraction reports a clear error and produces nothing. When the folder has only images and no text-based brand spec, extraction populates `assets/` with the images and flags that colors, typography, and voice require explicit specification. When the source contains contradictory information — \"Primary: #FF4D00\" on page 3 and \"Primary: #E7000B\" on page 12 — extraction surfaces both values and asks which is current. Every edge case produces a clear signal. No silent approximation.",
          "blocks": []
        },
        {
          "heading": "Two views the machines read directly",
          "text": "The markdown is canonical, and markdown is prose — an agent applying a palette wants values, not paragraphs. Extraction therefore emits two derived views alongside the seven files: `tokens.css`, every brand value as a custom property ready to import, and `tokens.json` in the W3C design-tokens shape that build tools and theme configs consume directly. Both are generated, never authored; both regenerate on every /petals update. One honesty rule carries over from extraction itself: a flagged value is never tokenized — a generated view must not launder a guess into a value. For the human reading rather than building, the [brand book](brand-book.tend.html) renders the same directory back as a single page.",
          "blocks": []
        },
        {
          "heading": "Families: shared truth up, deltas down",
          "text": "When the source material describes an organization with named products, extraction writes the shared truth to the umbrella files and each product's own facts — accent claim, mark, tagline, terminology — to `.brand/products/<product>/`. Deltas only; an absent file inherits the umbrella entirely. A single-brand source stays flat and never sees the structure. porto itself is the living case: plotplot is the umbrella, petals the product layer, and the seam between them is exactly where the mark and the tagline live.",
          "blocks": []
        },
        {
          "heading": "The brand that arrives before the first line of code.",
          "text": "The payoff is what does not happen. Nobody pastes a hex code into a prompt. Nobody types \"Use Raleway for headings, not Inter\" at the start of every session. Nobody catches the framework's default blue in PR review and leaves a comment for the fourth time this week. Nobody discovers three months later that the campaign landing page used the 2023 palette because that was the only colors.ts the agent found.\n\nExtraction creates the layer that [Brand Distribution](brand-distribution.tend.html) propagates across projects and [Brand Check](brand-check.tend.html) audits against. Without extraction, there is nothing to distribute and nothing to check. With it, an agent given \"build a contact page\" — zero brand instructions in the prompt — produces output in the correct primary color, the correct heading font, the correct spacing scale, and the correct voice. `/petals check` on that output reports zero errors. The brand was ambient infrastructure: present, correct, and invisible.",
          "blocks": []
        },
        {
          "heading": "Where",
          "text": "petals/SKILL.md (auto-trigger conditions, hard validity rules, subcommand dispatch — the behavioral wrapper agents read). petals/references/extraction-guide.md (structured process for reading brand assets, incl. the derived machine views). petals/templates/ (DESIGN.md, colors.md, typography.md, voice.md, identity.md, components.md, layout.md — the output scaffolding). Emits .brand/tokens.css + .brand/tokens.json.",
          "blocks": []
        },
        {
          "heading": "How",
          "text": "The skill gives the agent a structured process, not extraction algorithms. For file-based sources, the agent scans the folder, reads each asset with its best native capability (vision for images, parsing for JSON/CSS, reading for markdown/PDF), synthesizes into the standard templates, copies asset files directly, and flags anything ambiguous. For website sources (§2a in extraction-guide.md), the agent navigates to the URL with Playwright MCP, reads computed CSS values via browser_evaluate (getComputedStyle), extracts rendered font stacks and page copy, downloads favicons and logo images, and flags every value as observed-usage rather than documented-brand. In both paths, color values must be explicit — either stated in source text or returned by the browser's layout engine. DESIGN.md follows the open 9-section DESIGN.md format. The SKILL.md auto-triggers on creative work and instructs agents to read .brand/ before generating and apply rules at generation time, not just check after. Family sources split into umbrella + product-layer deltas (extraction-guide 5a-pre).",
          "blocks": []
        },
        {
          "heading": "Fit",
          "text": "The entry point. Extraction creates the brand intelligence layer — the files, the skill, the behavioral contract. Distribution gets it into projects. Check audits against it. Without extraction, there's nothing to distribute and nothing to check against.",
          "blocks": []
        },
        {
          "heading": "Impact",
          "text": "An agent in a project with .brand/ and the petal skill, given \"build a contact page\" with zero brand instructions in the prompt, produces output using the correct primary color, heading font, spacing scale, and brand voice. /petals check on the output reports zero errors. Nobody pasted a hex code. The brand was ambient infrastructure — present, correct, and invisible.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "A brand written from petals' templates is fully read: petals tokens derives every colour, petals check judges its contrast pairs, and the faux-style rule reads its faces, whatever prefix the brand's CSS uses (issue #35)",
          "method": "code",
          "who": null,
          "evidence": "tests/template-brand.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "5b9e11b96fa606",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "An agent that follows the extraction guide takes every value a folder states and copies its files whole, invents nothing, and asks for what is missing",
          "method": "agent",
          "who": null,
          "evidence": "tests/extraction/rubric.md",
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c3",
          "claim": "The ambient context check. An agent with petal's SKILL.md installed and .brand/ populated, given a creative task with NO brand instructions in the prompt, produces output using palette colors, correct fonts, and brand voice - verified by running /petals check on the generated output and getting zero errors.",
          "method": "agent",
          "who": null,
          "evidence": "SKILL.md",
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c4",
          "claim": "The SKILL.md auto-trigger description causes the agent to read .brand/ when the prompt mentions building UI, writing copy, or working on visual output - without the user invoking petal explicitly.",
          "method": "agent",
          "who": null,
          "evidence": "SKILL.md",
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c5",
          "claim": "Extraction emits derived machine views — .brand/tokens.css (CSS custom properties) and .brand/tokens.json (W3C design-tokens shape) — whose values match the canonical markdown; flagged values are never tokenized. Deterministic regeneration is provided by `petals tokens`.",
          "method": "code",
          "who": null,
          "evidence": "tests/export-tokens.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "56a089c7bb0392",
          "principal": "cli"
        }
      ],
      "needs": [
        "ground"
      ],
      "children": [],
      "for": [
        "brand-operator",
        "shipping-developer",
        "ai-agent"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/brand-extraction.tend.html) by `loop migrate`",
        "2026-11-05 v1 steps collapsed; history in git",
        "2026-11-05 The .brand/ file format contract is defined by the templates in this feature. brand-distribution and brand-check reference specific file names from it. Changes to file names require coordinated updates. — Format contract must be explicit and owned. Extraction owns it.",
        "2026-11-05 Petal never infers colors from visual samples. Colors must be explicitly stated as hex, RGB, or CMYK in source materials. Missing explicit values → flagged, not guessed. — LLMs make confident color approximations that are often ±1 in hex. This silently corrupts the brand. Explicit-only is safer.",
        "2026-11-05 The SKILL.md body is part of extraction's deliverable. It provides the behavioral contract that makes .brand/ files actionable — auto-trigger conditions, hard validity rules, progressive disclosure, subcommand dispatch. — Without the skill wrapper, .brand/ is passive documentation. The skill IS the agent-facing surface.",
        "2026-11-05 Website extraction uses Playwright MCP and WebFetch — tools the agent already carries. This is the same class of capability as vision for PDFs: a native agent tool repurposed for brand extraction. No new dependency is added to the project. — The agent's MCP configuration already includes Playwright (mcp__playwright__browser_*) and WebFetch. These are installed, configured, and available — the same way Read and Bash are. Using them for website extraction costs nothing and adds nothing. The alternative (treating a URL as unreachable, or requiring a human to manually copy-paste CSS values) is worse than using a tool that's already there.",
        "2026-11-05 v1: enabled #brand-distribution (user-journey edge — v2 `## Needs` is dependency-only; not migrated as a graph edge)",
        "2026-11-05 v1: enabled #brand-check (user-journey edge — v2 `## Needs` is dependency-only; not migrated as a graph edge)",
        "2026-11-05 cli: tend2 migration: claimed checks reopened where the evidence is a document or a script that is not a test, or a file not on master; only checks backed by tests/check.spec.sh were re-earned",
        "2026-11-11 cli: #35 fixed. The seven templates now write the format the scripts read, and every script reads the brand's own token prefix through brand_prefix in lib/common.sh. Proved on larch, a fictional --larch- brand (tests/template-brand.spec.sh, 40 failures before); plotplot's fixtures derive byte-identical tokens. A brand with no single prefix skips only the token-drift comparison, with a warning. Follow-ups: #38 (apply-overrides), #39 (product accents)",
        "2026-12-25 cli: eleven open checks named the guide they describe, so they could never pass (issue #99). They are one judged check now, against tests/extraction/rubric.md. Off the map: that the skill folder holds its files (skill-size and skill-lint hold every path), and that extraction adds no server or dependency (it is a guide, and petals takes only the standard library)"
      ],
      "releases": null,
      "release": null,
      "state": "open",
      "proof": {
        "from": [
          "brand-extraction"
        ],
        "pass": 2,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 3
      },
      "capture": null
    },
    {
      "id": "brand-operator",
      "kind": "persona",
      "title": "Brand Operator",
      "dek": "A senior developer or tech lead who translates between the brand steward's world (PDFs, design-tool files, brand guidelines) and the development world (git repos, markdown files, CLI tools). They set up brand infrastructure once, maintain it when the brand changes, and otherwise trust it to run. Their week: PR reviews, architecture decisions, unblocking their team. They use git, CLI, and markdown as naturally as breathing. They are not a designer — but they're the person the designer comes to when the brand needs to reach the product.",
      "narrative": [
        {
          "heading": null,
          "text": "Maria opens her laptop at 9pm after the kids are down. She has 90 minutes before she crashes. The brand team sent her a 40-page PDF yesterday — the new palette, the updated voice guide, the fresh logo variants. She's supposed to get this into six projects. Every agent is still generating the old accent color. Nobody else on the team knows how to bridge the gap between a PDF and an agent's context window. She's the bridge. She points petals at the folder. One command. Five minutes later, .brand/ exists. She pushes it to the central repo, tags v2.0.0, and closes her laptop. Three days later, a developer on the dashboard project opens a session and types 'build a pricing page' — the agent produces output in the new brand colors without anyone pasting a hex code. The developer has never heard of Maria. They don't need to.",
          "blocks": []
        },
        {
          "heading": "\"The brand team ships PDFs. I ship hex codes.\"",
          "text": "\"I don't pick the blue. I don't choose the font. I'm the person who makes sure the agent knows the blue is `#2F99A4` and the heading is Raleway Bold, not Inter SemiBold — because the brand team spent six months on that decision and the agent starts from zero every session.\"\n\n\"If I skip this, someone's agent ships `#3B82F6` into production tomorrow. I know because I've caught it. The agent didn't know any better. That's what I fix — not the hex code, the system that let the agent get it wrong in the first place.\"\n\n\"Everyone assumes the brand just flows to the code. It doesn't. Someone has to read the 40-page PDF and turn it into files an agent can load in 2,000 tokens. I'm that person. After that, I'm not needed — the infrastructure runs itself.\"",
          "blocks": []
        },
        {
          "heading": "Tuesday at 9:17pm, the message from Design arrives",
          "text": "The kids are down. Maria opens her laptop. A chat notification from the brand team: \"New palette PDF attached. Accent changed to #FF4D00 — please update everywhere.\" The PDF is 40 pages. Six projects are still generating the old accent.\n\nShe points petals at the folder. One command. The agent reads the PDF, identifies every color value, catalogs the font hierarchy, copies the new logo SVGs. Five minutes later, `.brand/` exists. She opens `colors.md` — `accent: \"#FF4D00\"`, not `#E7000B`. She diffs against her mental checklist from the brand guide. The heading weight matches. Every asset is accounted for. She pushes to the central repo, tags `v2.0.0`. Twenty-two minutes total. She closes the laptop at 9:39pm.\n\nThree days later, a developer on the dashboard project types \"build a pricing page.\" The agent generates the hero in `#FF4D00` — a color the developer has never typed. The developer doesn't know the accent changed. They don't need to know Maria exists.\n\nSprint day one. New project repo, empty except for a README. Maria arrives at 8:30am and runs `/petal init --from brand-repo` before the first standup. Three minutes. She doesn't mention it. Nobody asks.\n\nTwo sprints later, a junior developer opens an agent session and types \"build a contact page.\" The agent produces the hero in the primary color, the heading in the correct font, the copy in brand voice. The developer pasted zero hex codes. They don't know Maria wired this up three sprints ago. It's not supposed to be visible.\n\nv1.3.0 drops mid-sprint. The central repo has a new tag. Primary color changed. Six projects are connected. Maria doesn't message anyone. On the next agent session in each project, drift detection fires — `.brand/` is behind. The agent shows what changed: new primary, updated logo. Four projects update immediately. Two have seasonal campaign overrides — they update without losing their custom palette. One project shows stale because a gitignore mistake blocked the fetch. Maria spots it in the drift report, fixes it in 30 seconds. By Friday, zero projects are on `v1.2.0`.",
          "blocks": []
        },
        {
          "heading": "Nobody bridges the PDF and the prompt",
          "text": "A brand team ships a 40-page PDF. A developer opens an IDE. An agent generates UI. These things share no format, no vocabulary, no protocol. The PDF is a human document made for human eyes. The agent reads markdown, JSON, and code. They need a translator.\n\nMaria is that translator. She takes what the brand team produces — PDFs, design-tool libraries, asset folders, chat messages about accent colors — and turns it into structured `.brand/` files that every agent in the org reads on startup. She doesn't design the brand. She doesn't consume the brand. She builds the pipe that carries brand intelligence from the design team's shared drive to the agent's context window — exactly once, correctly, with explicit values and no guesses.\n\nIf this persona didn't exist, the brand stays in the PDF. Agents default to framework blue and Inter on every session. Developers paste hex codes into prompts — sometimes correctly, sometimes from memory, sometimes not at all. Reviewers spend 40% of their review time catching brand violations that the agent could have caught itself. When the brand changes — and it always changes — nobody knows which projects updated and which are silently running last year's palette.\n\nThe damage compounds with every agent deployed. Ten agents across six projects, each producing UI without brand context, each PR needing manual brand review. The [brand extraction](brand-extraction.tend.html) tool is the hammer; Maria is the hand that swings it. Without her, the tool sits unused and the brand team's months of work rot in a shared drive, beautiful and invisible.",
          "blocks": []
        },
        {
          "heading": "Nobody designed this job. It appeared when agents started writing code.",
          "text": "Maria's role didn't exist two years ago. The brand team designed PDFs for human designers. The engineering team wrote CSS by hand and knew the palette by heart. Agents changed the equation. They produce more code than any human team, but they start from zero every session. Someone has to bridge that gap. It became Maria's job by default — she was the one who caught the first `#3B82F6` in review and asked \"why doesn't the agent know our brand?\"\n\nThis archetype matters because it names a role that already exists in every AI-assisted engineering team but isn't on any org chart. Every team has a Maria — the person who catches brand drift, who pastes the hex codes into the prompt when they remember, who Slacks the team when the palette changes. Petals makes that role a first-class operation: one command instead of forty chat messages, a central repo instead of tribal knowledge, files instead of hope. The work Maria already does — just intentional, automated, invisible.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [
        {
          "text": "When the brand team sends me a 40-page PDF brand guide, a folder of logo SVGs, and a chat message about the new accent color (#FF4D00, not #E7000B, \"please update everywhere\"), because every AI agent across six projects is still generating the old accent color and nobody else on the team knows how to bridge the gap between a PDF and an agent's context window, we believe I should be able to point petal at that folder and get a complete, correct .brand/ directory in one command — colors extracted to hex, fonts identified, voice rules captured, logos copied — without manually typing 47 hex codes or guessing which font weight is the heading weight. We'll know we got it right when the generated colors.md contains #FF4D00 as the accent (not #E7000B, which was the old accent), the generated typography.md names the correct heading font family and weight, and every asset in assets/ matches its source — verified by diffing the output against known values from the brand guide.",
          "source": "guessed",
          "id": null
        },
        {
          "text": "When I start a new project repo and the team expects their agents to produce on-brand output from day one, because if brand isn't set up before the first agent session, the first PR will hardcode the framework's default blue into the hero section and someone (me) will catch it in review, we believe one command should pull the current brand into .brand/ and wire it into the project so every future agent session reads brand context without anyone thinking about it. We'll know we got it right when a developer who has never heard of petal opens a new agent session in this project, types \"build a contact page,\" and the agent produces output with the correct primary color, heading font, and voice tone — without the developer pasting a single hex code into the prompt.",
          "source": "guessed",
          "id": null
        },
        {
          "text": "When the central brand repo gets a new tag (v1.2.0 to v1.3.0 — primary color changed, new logo variant added), because I can't manually message every developer on every project and hope they update before their next agent session, we believe every connected project should detect the drift automatically on the next /petal check or agent session, show what changed, and update with one command without losing project-specific overrides. We'll know we got it right when six projects detect the v1.3.0 drift on their next agent session, four update immediately, two with campaign overrides update without losing their seasonal palette, and zero projects are still silently using v1.2.0 two weeks later.",
          "source": "guessed",
          "id": null
        }
      ],
      "signals": [],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/brand-operator.tend.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "component-contracts",
      "kind": "loop",
      "title": "component-contracts: one home per component, and the check knows it",
      "dek": "Every component has one home and a contract naming its states and tokens, and the check flags a component that was rebuilt instead of reused. Phase 5 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "petals ships blank component and family contract forms and a guide, and petals tokens --check fails a contract that cites a token the brand does not define, naming the file and the token (issue #6)",
          "method": "code",
          "who": null,
          "evidence": "tests/contract-tokens.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "3a4dfc30bfd41e",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "A generated brand writes the starter components as real code, with a contract per component in .brand/components/ naming its home, states and tokens (issue #6)",
          "method": "code",
          "who": null,
          "evidence": "tests/components.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "19f13018097bb5",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "Each starter component's preview page shows every state its contract names (issue #6)",
          "method": "code",
          "who": null,
          "evidence": "tests/components.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "794921f8097bb5",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "A raw button or checkbox in a file that does not import the component is flagged with the component's home (issue #7)",
          "method": "code",
          "who": null,
          "evidence": "tests/reuse.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "31df69379dec57",
          "principal": "cli"
        },
        {
          "id": "c5",
          "claim": "A second definition of a contracted component outside its home is flagged (issue #7)",
          "method": "code",
          "who": null,
          "evidence": "tests/reuse.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "d08afc979dec57",
          "principal": "cli"
        },
        {
          "id": "c6",
          "claim": "A component with several homes is one contract: the class of any home is a use, and a file that is any home may build it (issues #108 and #109)",
          "method": "code",
          "who": null,
          "evidence": "tests/reuse.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "4b1061b79dec57",
          "principal": "cli"
        },
        {
          "id": "c7",
          "claim": "A use of a component without an attribute its contract needs is flagged, so a toggle without role=switch fails (issue #128)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "9672afd58d440d",
          "principal": "cli"
        },
        {
          "id": "c8",
          "claim": "petals tokens --check names a contract state that puts words in a colour the brand calls decorative, and stays silent when the row cites it for a fill or a border (issue #114)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "7c5fa2958d440d",
          "principal": "cli"
        },
        {
          "id": "c9",
          "claim": "The starter set has the parts of a form, a list with its empty state, a status label and a small button for rows, each with a contract; writing it into a brand with button rules of its own prints them (issue #131)",
          "method": "code",
          "who": null,
          "evidence": "tests/components.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "47412f28097bb5",
          "principal": "cli"
        },
        {
          "id": "c10",
          "claim": "A graft screen control whose kind matches no component contract is flagged (issue #8)",
          "method": "code",
          "who": null,
          "evidence": "tests/graft-seam.spec.sh",
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c11",
          "claim": "Kill test: across two bootstrapped projects, no rebuilt component and no off-token value passes the check",
          "method": "code",
          "who": null,
          "evidence": "tests/kill-test.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "95fa50ce075b45",
          "principal": "cli"
        }
      ],
      "needs": [
        "generated-brand"
      ],
      "children": [],
      "for": [
        "ai-agent",
        "shipping-developer"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-11 cli: split issue #6 by what it needs. The contract format (forms in templates/components/, guide in references/components.md, a Home table whose Covers column the reuse check reads) and the token guard ship now and serve any brand. Generating starter components and their preview pages waits for #generated-brand, as its first two checks already say",
        "2026-11-11 cli: the reuse check (issue #7) reads each contract's Home table. Outside the home, a raw element its Covers column names, without the contract's class, is an error naming the home; the home itself, a classed use, a capitalised component and quoted markup are fine. A second definition under a new name is not detected yet",
        "2026-12-24 cli: a Home table with two rows was read as two contracts, so the first row answered alone: the kit's own class failed (#109) and a component was called a rebuild of itself (#108). A component is now one contract with all its homes. The old test of a home passed because its file carried the class, so it proved nothing and is replaced. In cfx-errors 12 false findings went and in cfx-status 2, over 80 files with nothing new",
        "2026-12-24 cli: petals controls writes one stylesheet and eight contracts, and shows every state. The held states on the page come from the real rules, rewritten when the page is made, so the stylesheet ships no test classes and a state without a rule shows as missing. Petals' own check refused the first draft: inner rings that were no brand shadow, and a tick the colour of its box",
        "2026-12-24 cli: the kill test spec keeps the six pages agents built for two invented brands. A search that shares no code with petals reads them, and each planted fault must be seen by both. A stray shadow, radius, spacing step or type size only warns, so such a page still passes"
      ],
      "releases": null,
      "release": null,
      "state": "open",
      "proof": {
        "from": [
          "component-contracts"
        ],
        "pass": 10,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 1
      },
      "capture": null
    },
    {
      "id": "context-waste",
      "kind": "opportunity",
      "title": "Context Waste",
      "dek": "The agent's context window holds ~200K tokens. The task needs most of them. Loading full brand guidelines burns 5,000-15,000 tokens before the work starts — adding latency, cost, and eating budget that should go to the task. Claude Skills proved progressive disclosure works: ~100 tokens at discovery, ~2,500 at activation, references on demand. But no brand tool implements it. They all dump the full spec into context. The agent pays for brand rules it never uses while the task starves for tokens.",
      "narrative": [
        {
          "heading": "The skill costs about 1,000 tokens. The task gets the rest of the window.",
          "text": "The agent opens a session. The task is a multi-screen feature: auth flow, onboarding, dashboard. The prompt alone is substantial. Every token counts. Before petals, loading brand context meant either skipping it (and generating generic UI) or dumping the full 15,000-token brand guidelines into context — eating 7.5% of the budget before the task even starts.\n\nWith petals, the agent discovers the skill at ~100 tokens. When creative work activates, it loads SKILL.md: 749 words, about 1,000 tokens, held under 900 words by tests/skill-size.spec.sh. Each rarer task (init, update, the book, the hooks) has its own file in references/ that loads only for that task. It reads `colors.md` for the palette, just that file. Voice and typography stay on disk until copy or UI work needs them. Total brand context: under 3,000 tokens. The rest goes to the task. The agent produces on-brand output without the brand consuming the budget.\n\nThat's progressive disclosure working. The agent loads what it needs when it needs it, not the entire brand spec on every session. The cost of brand compliance is proportional to the creative surface area, not to the size of the brand spec.",
          "blocks": []
        },
        {
          "heading": "The agent's cost model is the design constraint",
          "text": "We're betting that token cost drives agent behavior more reliably than any instruction we write. If brand context costs 15,000 tokens, the agent skips it. If it costs 3,000, the agent loads it. The entire architecture — separate markdown files, progressive disclosure, SKILL.md tiering — is designed around this bet.\n\nThe risk: we're wrong about the threshold. Maybe 3,000 tokens is still too expensive for a budget-constrained agent, and the real threshold is 1,000. Or maybe the threshold isn't about token count at all — it's about latency, or context switching cost, or the agent's internal prioritization of instructions over files. We don't have data on what actually drives agent loading behavior because nobody has instrumented it.\n\nAdditional risk: our progressive disclosure model assumes three tiers (discovery → activation → on-demand), but the agent might treat all three as one load event. If the agent reads SKILL.md and immediately follows every reference to `colors.md`, `typography.md`, and `voice.md` — loading all 15,000 tokens despite our tiered design — progressive disclosure is theater. The files are separate but the agent reads them sequentially in one pass.",
          "blocks": []
        },
        {
          "heading": "2-3 focused files outperform one monolithic spec. Nobody applied this to brand.",
          "text": "Agents perform better with smaller, focused context files than with comprehensive single documents. The improvement is 18.8 percentage points on task success. The mechanism is straightforward: less context means less noise, which means better attention to the relevant rules.\n\nClaude Skills built progressive disclosure into their architecture based on this finding — ~100 tokens at discovery, ~2,500 at activation, references on demand. It works for code generation, data analysis, document processing — every domain where agents need structured guidance.\n\nBut no brand tool implements it. The brand tools we reviewed all dump the full brand spec into context. Some of them recognize the problem (one ships a `brand-runtime.json` is explicitly designed to be \"compact\") but none of them implement tiered loading. The Claude Skills pattern exists, it's proven in other domains, and it's directly applicable to brand context. Nobody has connected those dots. Petals does.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [
        "2 to 3 focused files outperform one comprehensive file by 18.8 points in a published skills benchmark · from external research"
      ],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [
        "shipping-developer",
        "brand-operator",
        "ai-agent"
      ],
      "jobEdges": [],
      "solvedBy": [
        "brand-check"
      ],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/context-waste.tend.html) by `loop migrate`",
        "2026-11-11 cli: measured SKILL.md at 6,380 words (about 8,500 tokens), against the ~2,500 this page claimed. Its rare-task sections moved to references/ and the check spec it restated was cut to the agent's own part; it is now 749 words, held by tests/skill-size.spec.sh"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "derive-tokens",
      "kind": "loop",
      "title": "derive-tokens: derive, never hand-edit",
      "dek": "Every machine view of the brand is derived from the markdown, and a check fails when the two disagree. Phase 2 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "tokens.css and tokens.json are derived from the markdown, and `--check` fails when a markdown value changed and the tokens did not",
          "method": "code",
          "who": null,
          "evidence": "tests/tokens-check.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/",
            "test/fixtures/tokens/"
          ],
          "state": "pass",
          "stamp": "ecafb6e82172f6",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "petals marks reproduces the umbrella's marks byte for byte",
          "method": "code",
          "who": null,
          "evidence": "tests/marks.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/marks/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "95eb2607ea87e5",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "The copy of petals in jahala/plotplot carries a version stamp, and a check reports when it lags the latest petals tag",
          "method": "code",
          "who": null,
          "evidence": "tests/vendor.spec.sh",
          "reads": [
            "petals/lib/petals/"
          ],
          "state": "pass",
          "stamp": "5a28eeec42787a",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "`petals tokens --check` names every contrast pair whose colours miss the class its row gives, and every stated ratio that is not the measured one (issue #103)",
          "method": "code",
          "who": null,
          "evidence": "tests/tokens-check.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "2b028ff12e170c",
          "principal": "cli"
        },
        {
          "id": "c5",
          "claim": "A row that becomes no token (a name CSS cannot hold, a dark value no dark block declares) is named by `petals tokens`, and `--check` fails on it (issues #125 and #127)",
          "method": "code",
          "who": null,
          "evidence": "tests/tokens-check.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "18a444212e170c",
          "principal": "cli"
        }
      ],
      "needs": [
        "stop-false-passes"
      ],
      "children": [],
      "for": [
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: c1 was stamped against tests/export-tokens.spec.sh, which never runs a --check mode (none exists yet); it now names tests/tokens-check.spec.sh",
        "2026-11-11 cli: #22 and #64: Shadow Recipes gain an optional Night column, agreed with plotplot. export-tokens derives it into the dark block and group; check.sh reads it and the hard-coded plotplot swap is gone. A light recipe used in a dark block warns and names the night recipe. Without the column nothing night is derived or judged"
      ],
      "releases": null,
      "release": null,
      "state": "done",
      "proof": {
        "from": [
          "derive-tokens"
        ],
        "pass": 5,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "distribution-drift",
      "kind": "opportunity",
      "title": "Distribution Drift",
      "dek": "The brand changes. New logo. Palette refresh. Voice shift. Someone Slacks every team. Some projects update. Some don't. Six months later, three different versions of the brand exist across the org's codebases. The brand operator's careful update reached nobody consistently. New projects copy-paste a colors.ts from a random repo and hope it's current. There is no mechanism to propagate a brand change — only chat messages and hope.",
      "narrative": [
        {
          "heading": "Six projects. One brand repo. Zero chat messages.",
          "text": "The brand team tags `v1.3.0` on the central repo. Maria doesn't message anyone. She doesn't file a ticket. She doesn't paste hex codes into a shared document and hope. The next agent session on each connected project detects the drift — `.brand/` is behind. The agent shows what changed: new primary color, updated logo. Four projects update immediately. Two have campaign overrides — they update without losing their seasonal palette. By Friday, zero projects are still silently on `v1.2.0`.\n\nThat's distribution working. The brand travels through git, not through chat messages. Projects don't fossilize. New projects don't copy-paste a `colors.ts` from a random repo and hope it's current. They run `/petal init --from` and get the canonical brand, version-pinned, always current, never drifting silently.",
          "blocks": []
        },
        {
          "heading": "Git is the distribution layer. That's either genius or naive.",
          "text": "We're betting that git is sufficient for brand distribution — that the same mechanism developers use for code works for brand files. Git is already authenticated. Already versioned. Already understood by every developer. What it lacks — push notifications, real-time sync, centralized enforcement — are features we argue are unnecessary. Next time an agent works, it notices the drift. That's fast enough.\n\nThe risk: projects go months without an agent session. A brand update lands in the central repo, tagged and ready, and sits there because nobody opened a session on the legacy admin dashboard in six weeks. When someone finally does, the drift is 14 versions deep and the merge is painful. The countermeasure — `/petal update` can run in CI on a schedule — is not built in v1. Without it, distribution relies on agent sessions as the sync trigger, and cold projects stay cold.\n\nA subtler risk: the central repo becomes a bottleneck. One person — Maria — owns the brand repo. If she's on vacation when the palette changes, the central repo is stale and every project is frozen. Distribution that flows through a single human is not distribution — it's a queue. The fix (multiple maintainers, CI-pushed updates from design tools) is organizational, not technical. But the tool doesn't solve the organizational problem; it just makes the queue visible.",
          "blocks": []
        },
        {
          "heading": "Every company with more than three projects has this scar",
          "text": "One brand tool ships a `brand.md` file specifically to prevent distribution drift. Another's entire architecture is built around a portable `.brand/` directory. A third publishes `brand.json` at their domain root to keep external agents current. Three independent companies, three different approaches, one shared pain: brand changes don't propagate.\n\nThis isn't theoretical. Every company with more than three projects and a brand identity has at least two different palettes in production right now. The marketing site uses last year's colors. The dashboard updated last month. The docs site never got the memo. Nobody checks unless a customer notices. When someone finally audits, they find `#E7000B` living in a footer that should have been `#FF4D00` since March.\n\nThe pattern is consistent: the brand team ships a change, someone announces it in chat, and the announcement decays. People leave channels. People skim and forget. People copy-paste the old `colors.ts` because that's what they found first. The announcement-based distribution model — which every company uses because there is no alternative — fails silently, constantly, everywhere. Petals replaces the announcement with infrastructure. The brand doesn't get announced. It gets fetched.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [
        "Brand distribution tools name drift across projects as their core value; every company with more than three projects and one brand meets it · from the competitor analysis",
        "metric: nine days between the heading-face change and the first page that noticed, across five product pages · from the petals start prompt, 2026-11-05"
      ],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [
        "brand-distribution"
      ],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/distribution-drift.tend.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "family-and-pages",
      "kind": "loop",
      "title": "family-and-pages: one brand change reaches the whole family",
      "dek": "A brand change is carried through every product, a family report says what it has not reached yet, both by recipe, and the family's product accents stay apart. Phase 7 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "petals' own messages follow its brand's voice: no finding, summary or result line it prints contains an em dash",
          "method": "code",
          "who": null,
          "evidence": "tests/own-voice.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "5d2713c13043d8",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "The README's Try it command prints exactly the output it shows, its version is petals --version, and it passes petals' own check",
          "method": "code",
          "who": null,
          "evidence": "tests/readme.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "fbee289a703e48",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "petals accents names every two product accents people may take for one colour, in either theme, and lists colours still free with their nearest neighbour and text colour (issues #14, #95)",
          "method": "code",
          "who": null,
          "evidence": "tests/accents.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "df3687dcdcf880",
          "principal": "cli"
        }
      ],
      "needs": [
        "derive-tokens",
        "stem-bed"
      ],
      "children": [],
      "for": [
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: took petals' own landing-page check from stop-false-passes: archive #21 rebuilds the page from the reference, which is the honest way for it to pass",
        "2026-11-05 cli: cut archive #18 (product frames) and archive #21 (bed page builder) to recipes in SKILL.md with the owner's yes: rare tasks are instructions, not commands",
        "2026-11-05 cli: rebuilt index.html from plotplot v1.11.0's reference product page, following plotplot-design's notes: tagline as the sign line, bed-word ink with a petals underline, one real frame titled with what ran, a proof band from the repo's own numbers. The brand it was built from is frozen as test/fixtures/brand-plotplot-v1.11.0 so both checks hold when the pin moves",
        "2026-11-05 cli: the owner asked for a frame showing more than fonts; the demo hero now carries one slip per dimension, and the README quotes the same run, held by tests/readme.spec.sh",
        "2026-11-11 cli: petals printed em dashes its own brand bans, in sixteen finding messages and the result line (issue #17). Each became a comma, colon or full stop; the result line now reads FAIL (n error(s) to fix, m warning(s) to review), matching PASS",
        "2026-12-24 cli: 2026-12-24: the page about petals moved to plotplot.ai/petals on the owner's word of 2026-11-13 (issue #97), so its two checks left this map with index.html",
        "2026-12-25 cli: the family report and /petals change are recipes, not commands (issues #1 and #2): both run when the brand changes, and petals fetch, drift and check already do every step. Tried by hand on 2026-12-25 on six live pages: all pass brand v1.15.4, and one product's repository still names the brand's old home, which drift alone calls one version behind. Worth a command when a family report is run every week",
        "2026-12-25 cli: correction: the product that seemed to name the brand's old home did so only in an outdated checkout; its main branch names the current one and pins v1.15.4. The recipe now says to work from a fresh copy of the main branch"
      ],
      "releases": null,
      "release": null,
      "state": "done",
      "proof": {
        "from": [
          "family-and-pages"
        ],
        "pass": 3,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "file-stages",
      "kind": "loop",
      "title": "file-stages: mockups may invent content, production may not",
      "dek": "Every file has a stage. Mockup paths are declared in config and everything else is production. Content-truth rules are notes in a mockup and block in production; brand rules hold in both. Part of phase 3 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "Invented content under a declared mockup path is a note, and the same content under a production path blocks",
          "method": "code",
          "who": null,
          "evidence": "tests/stages.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "cd4fccc962a249",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "A file in no declared stage is judged as production",
          "method": "code",
          "who": null,
          "evidence": "tests/stages.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "fb341da962a249",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "Brand rules give the same findings in a mockup and in production",
          "method": "code",
          "who": null,
          "evidence": "tests/stages.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "11fbac3962a249",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "A change that moves a mockup file with invented content into a production path blocks",
          "method": "code",
          "who": null,
          "evidence": "tests/stages.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "5233214962a249",
          "principal": "cli"
        }
      ],
      "needs": [
        "stem-bed"
      ],
      "children": [],
      "for": [
        "shipping-developer",
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: content-truth rules were planned in the phase 6 pack, but stages relax nothing without them; three deterministic ones landed here (placeholder, dummy contact, dead link). Invented testimonials cannot be told from text, so they stay an agent judgment. A file moved into a production path is a production file, so the per-file check blocks it; the gate (#4) adds the diff view"
      ],
      "releases": null,
      "release": null,
      "state": "done",
      "proof": {
        "from": [
          "file-stages"
        ],
        "pass": 4,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "garden",
      "kind": "loop",
      "title": "Petals",
      "dek": "Petals is the brand layer for AI coding agents. It's a skill that takes whatever a company already has — a 40-page brand PDF, a folder of logo SVGs, a color palette in JSON, a style guide in someone's head — and turns it into a clean, structured .brand/ directory that every agent in every project can read. Agents write UI and copy. Petals makes sure they write it on-brand. No new tools to learn. No servers to deploy. No databases to maintain. Just files.",
      "narrative": [
        {
          "heading": null,
          "text": "Here's what happens today. An agent opens a session. Someone types \"build a pricing page.\" The agent picks the framework's default blue — it has no reason not to. Uses Inter because that's what shipped with the template. Writes headline copy that sounds like every other SaaS landing page on the internet. Someone catches it in PR review. Someone else pastes the hex codes into the prompt next time. Everyone burns time and tokens on setup that should be invisible. And when the brand changes — new logo, palette refresh, voice shift — someone has to message every team and hope the old brand dies quietly. It never does. The brand team spent months on that identity. The PDF is beautiful. It means nothing to an agent.",
          "blocks": []
        },
        {
          "heading": "Maria opens her laptop at 9pm after the kids are down.",
          "text": "She has 90 minutes before she crashes. The brand team sent her a 40-page PDF yesterday — the new palette, the updated voice guide, the fresh logo variants. She's supposed to get this into six projects. Every agent in every project is still generating the old accent color. Nobody else on the team knows how to bridge the gap between a PDF and an agent's context window. She's the bridge.\n\nShe points petals at the folder. One command. The agent reads the PDF, extracts the hex codes, catalogs the font weights, copies the logo files, captures the voice rules. Five minutes later, `.brand/` exists — clean, structured, agent-readable. She pushes it to the central repo. Tags `v2.0.0`. Done.\n\nThree days later, a developer on the dashboard project opens a session. Types \"build a pricing page.\" The agent reads `.brand/` — no hex codes pasted into the prompt, no brand context in the message. The output uses the new primary color, the correct heading font, the new voice tone. The developer has never heard of petals. They don't need to.\n\nThis is the world petals builds. Brand as ambient infrastructure — present, correct, and invisible.",
          "blocks": []
        },
        {
          "heading": "The gap between the PDF and the prompt",
          "text": "Every modern engineering team has AI agents generating UI and copy. Every company has a brand — colors, fonts, voice, logos — defined in PDFs, design-tool libraries, and asset folders. These two things have never properly talked to each other.\n\nToday, the interaction looks like this: an agent opens a session. Someone types a prompt. The agent picks the framework's default blue — it has no reason not to. Uses Inter because that's what shipped with the template. Writes headline copy that sounds like every other SaaS landing page on the internet. Someone catches it in PR review. Someone else pastes the hex codes into the prompt next time. Everyone burns tokens on setup that should be invisible.\n\nWhen the brand changes — new logo, palette refresh, voice shift — someone Slacks every team. Some projects update. Some don't. Six months later, three different versions of the brand exist across the org's codebases. The brand team spent months on that identity. The PDF is beautiful. It means nothing to an agent.\n\nPetals closes this gap. It translates the brand team's PDF into a `.brand/` directory that agents read natively. It wraps those files in a skill that tells the agent *when* to read them and *how* to apply them. And it distributes that intelligence across every project — automatically detecting drift, preserving project overrides, keeping one canonical brand wherever agents work.",
          "blocks": []
        },
        {
          "heading": "Three surfaces, one brand truth",
          "text": "The [brand extraction](brand-extraction.tend.html) surface takes raw brand assets and produces structured intelligence. A 40-page PDF, a folder of SVGs, a JSON palette — the agent reads everything with its native capabilities (vision for images, parsing for structured data, reading for documents) and synthesizes it into a standard `.brand/` directory. DESIGN.md for the visual system. Colors, typography, voice, imagery — each as separate, focused files that agents can load progressively. No extraction algorithms. No browser automation. The agent already knows how to read a PDF. Petals gives it the structure.\n\nExtraction hands back two derived views alongside the markdown — `tokens.css` and `tokens.json`, the same values shaped for build tools and theme configs — and the [brand book](brand-book.tend.html) renders the whole directory back as a single page for the human who owns the brand: palette with measured contrast, type specimens, component exemplars an agent can copy verbatim, and every extraction flag waiting as a question at the top. The markdown stays canonical; the views are regenerated, never edited.\n\nThe [brand distribution](brand-distribution.tend.html) surface gets that intelligence into every project that needs it. A central brand repo — a plain git repository with `.brand/` at its root — serves as the single source of truth. Projects connect with one command. Fetches happen over HTTPS or shallow clone, automatically selecting the right strategy based on what's available. `.brand/` is gitignored — a cache, not source code. When the brand updates, every project detects the drift on its next agent session. Project overrides survive updates. No chat messages. No manual config edits.\n\nThe [brand check](brand-check.tend.html) surface closes the loop. Even the best agent misreads a file occasionally. Someone copies a component from a different project. A human edits agent output and introduces a hardcoded color. Check catches what slips through — before it reaches review. Colors against palette and contrast pairings. Fonts against hierarchy. Layout against scale. Surface against tokens. Forbidden terms against voice rules. Errors for violations that must be fixed; warnings for deviations close to the mark. Progressive disclosure: a color check loads `colors.md`, not the full DESIGN.md.\n\n<svg viewBox=\"0 0 720 180\" xmlns=\"http://www.w3.org/2000/svg\">\n  <rect class=\"tc-wh tc-frame\" x=\"10\" y=\"20\" width=\"200\" height=\"90\" rx=\"4\"/>\n  <rect class=\"tc-bg\" x=\"20\" y=\"32\" width=\"14\" height=\"12\" rx=\"2\"/>\n  <rect class=\"tc-bg\" x=\"38\" y=\"32\" width=\"14\" height=\"12\" rx=\"2\"/>\n  <rect class=\"tc-bg\" x=\"56\" y=\"32\" width=\"14\" height=\"12\" rx=\"2\"/>\n  <rect class=\"tc-ac\" x=\"74\" y=\"32\" width=\"14\" height=\"12\" rx=\"2\"/>\n  <rect class=\"tc-bg\" x=\"20\" y=\"50\" width=\"68\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"20\" y=\"58\" width=\"56\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-ac\" x=\"20\" y=\"66\" width=\"42\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-fg\" x=\"24\" y=\"76\" width=\"36\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"20\" y=\"88\" width=\"60\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"24\" y=\"96\" width=\"48\" height=\"4\" rx=\"1\"/>\n  <text x=\"110\" y=\"68\" text-anchor=\"middle\" font-size=\"13\" font-family=\"system-ui\" fill=\"#D97757\">Brand assets</text>\n  <text x=\"110\" y=\"68\" text-anchor=\"middle\" font-size=\"13\" font-family=\"system-ui\" fill=\"#D97757\">Brand assets</text>\n  <polygon class=\"tc-ac\" points=\"218,60 236,65 218,70\"/>\n  <rect class=\"tc-wh tc-frame\" x=\"244\" y=\"20\" width=\"200\" height=\"90\" rx=\"4\"/>\n  <rect class=\"tc-bg\" x=\"256\" y=\"28\" width=\"48\" height=\"6\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"256\" y=\"40\" width=\"176\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"256\" y=\"50\" width=\"160\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-ac\" x=\"256\" y=\"62\" width=\"140\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"256\" y=\"74\" width=\"168\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"256\" y=\"86\" width=\"150\" height=\"4\" rx=\"1\"/>\n  <text x=\"344\" y=\"68\" text-anchor=\"middle\" font-size=\"13\" font-family=\"system-ui\" fill=\"#D97757\">.brand/ files</text>\n  <polygon class=\"tc-ac\" points=\"452,60 470,65 452,70\"/>\n  <rect class=\"tc-wh tc-frame\" x=\"478\" y=\"20\" width=\"200\" height=\"90\" rx=\"4\"/>\n  <circle class=\"tc-ac\" cx=\"508\" cy=\"38\" r=\"6\"/>\n  <rect class=\"tc-bg\" x=\"496\" y=\"52\" width=\"68\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"496\" y=\"62\" width=\"82\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-ac\" x=\"496\" y=\"74\" width=\"58\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"496\" y=\"86\" width=\"72\" height=\"4\" rx=\"1\"/>\n  <text x=\"578\" y=\"68\" text-anchor=\"middle\" font-size=\"13\" font-family=\"system-ui\" fill=\"#D97757\">Agent writes UI</text>\n  <line class=\"tc-ln\" x1=\"300\" y1=\"115\" x2=\"200\" y2=\"155\"/>\n  <rect class=\"tc-wh tc-frame\" x=\"30\" y=\"140\" width=\"180\" height=\"30\" rx=\"3\"/>\n  <rect class=\"tc-bg\" x=\"50\" y=\"149\" width=\"140\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"60\" y=\"157\" width=\"120\" height=\"4\" rx=\"1\"/>\n  <text x=\"120\" y=\"168\" text-anchor=\"middle\" font-size=\"10\" font-family=\"system-ui\" fill=\"#8a8a86\">Central brand repo</text>\n  <line class=\"tc-ln\" x1=\"120\" y1=\"170\" x2=\"120\" y2=\"178\"/>\n  <line class=\"tc-ln\" x1=\"120\" y1=\"178\" x2=\"376\" y2=\"178\"/>\n  <line class=\"tc-ln\" x1=\"376\" y1=\"178\" x2=\"376\" y2=\"155\"/>\n  <polygon class=\"tc-ac\" points=\"370,160 376,150 382,160\"/>\n  <line class=\"tc-la\" x1=\"570\" y1=\"115\" x2=\"570\" y2=\"155\"/>\n  <rect class=\"tc-bg tc-frame\" x=\"478\" y=\"140\" width=\"184\" height=\"30\" rx=\"3\"/>\n  <circle class=\"tc-ac\" cx=\"510\" cy=\"155\" r=\"4\"/>\n  <rect class=\"tc-bg\" x=\"522\" y=\"149\" width=\"120\" height=\"4\" rx=\"1\"/>\n  <rect class=\"tc-bg\" x=\"530\" y=\"157\" width=\"100\" height=\"4\" rx=\"1\"/>\n  <text x=\"570\" y=\"168\" text-anchor=\"middle\" font-size=\"10\" font-family=\"system-ui\" fill=\"#8a8a86\">Self-audit before review</text>\n</svg>",
          "blocks": []
        },
        {
          "heading": "One brand, many products",
          "text": "plotplot is an umbrella: petals, tend, tilth, and the products still seeds all carry the shared family brand — palette, type, layout, surface, voice — plus their own product layer in `.brand/products/<product>/`: one claimed accent, a mark, a tagline, product terminology. Deltas only; everything absent inherits. The book, the tokens, and the check operate on the resolved brand, and the check knows the boundaries: another product's accent in your UI is a warning by name. One family, legible seams.",
          "blocks": []
        },
        {
          "heading": "Files are the API",
          "text": "Petals doesn't have a server. It doesn't have a database. It doesn't have a login page or a billing system or a credit counter. It has files.\n\n`.brand/` is a directory in the project root. Markdown for agents to read. JSON for tools to consume. Hard copies of brand assets for direct use. Any agent, any language, any tool can read it — because every tool already reads files.\n\nDistribution is git. The central brand repo is just a repository with a `.brand/` directory and version tags. Projects pull from it. Git is already authenticated, already versioned, already understood by every developer. Petals doesn't need to reinvent distribution — it just needs to connect projects to the source and surface drift when it happens.\n\nThe skill is a Claude Code skill directory — `SKILL.md` for the activation surface, `references/` for the detailed guides, `templates/` for the output scaffolding. Progressive disclosure keeps the context cost minimal: ~100 tokens when idle (just the name and description in the agent's skill registry), ~2,500 when activated (the full SKILL.md body), and references loaded on demand for specific tasks like extraction or audit.",
          "blocks": []
        },
        {
          "heading": "What petals is not",
          "text": "Petals is not an image generator. It doesn't produce marketing assets or generate social media graphics. It provides the brand context that generators need — the colors, the fonts, the voice rules. The generation is someone else's job.\n\nPetals is not a real-time firewall. It doesn't block every keystroke. It's context before work starts (the agent reads `.brand/` passively) and checkpoints at natural boundaries (the agent runs `/petals check` before marking work ready for review). Context keeps the agent on-brand at generation time. Check catches what slips through. Together, they're the steering wheel and the seatbelt — prevention and detection, not just one or the other.\n\nPetals is not a SaaS platform. No login, no billing, no uptime dependency. Files in a repo. Self-hosted by definition. The brand team controls the central repo. Developers control their projects. Git handles the plumbing.\n\nPetals does not infer colors from visual samples. If the brand guide says \"primary: teal\" without stating `#2F99A4`, petals flags it. LLMs make confident color approximations that are often ±1 in hex — close enough to look right, wrong enough to corrupt the brand over time. Explicit only. Missing values get flagged, not guessed.",
          "blocks": []
        },
        {
          "heading": "Where",
          "text": "Petals lives as a Claude Code skill directory — SKILL.md for the activation surface, references/ for the detailed extraction and audit guides, templates/ for the .brand/ output scaffolding, the petals command for everything that needs no judgement, such as checking a page or fetching the brand. Its output is .brand/ in the project root: markdown files for agents to read, JSON for tools to consume, hard copies of brand assets for direct use. .brand/ is gitignored — it's a cache, not source code. The canonical brand lives in a central git repo. Projects pull from it. Petals connects them.",
          "blocks": []
        },
        {
          "heading": "How",
          "text": "The core insight is that the agent already knows how to read a PDF. It already knows how to look at an image and describe the logo, extract the color swatch, identify the font. Petals doesn't build extraction algorithms. It gives the agent a structured process: scan the folder, read each asset with the best available capability — vision for images, parsing for JSON, reading for markdown — synthesize everything into the standard .brand/ format, and flag anything ambiguous for human confirmation. The output format is DESIGN.md — an open design-system format used by dozens of brands — extended with supporting files for voice, imagery, and components that DESIGN.md doesn't cover. Distribution is git: a central brand repo tagged with versions, projects fetching over HTTPS or shallow clone. No push, no webhook — next time an agent works, it notices the drift. Files are the API.",
          "blocks": []
        },
        {
          "heading": "Fit",
          "text": "Petals sits at the intersection of two things that have never properly talked to each other: brand identity — visual systems, voice guidelines, asset libraries — and AI coding agents, the tools now generating most UI and copy in modern teams. The design-tool ecosystem has spent decades making brand human-readable. The AI ecosystem needs it machine-readable. Petals is the bridge — a single translation step, file-based so it works with any agent, open-source so it's inspectable and extensible, and progressive in its context loading so it adds negligible cost when idle and exactly the right information when active.",
          "blocks": []
        },
        {
          "heading": "Impact",
          "text": "When this works, brand becomes ambient infrastructure. A developer opens a project they've never seen, types \"build a contact page,\" and the agent produces output in the right colors, the right fonts, the right voice. Nobody pasted a hex code. Nobody burned tokens on setup. PR reviews stop catching color mismatches and start catching real problems. When the brand updates, projects detect the drift on their next agent session — no chat messages, no manual config edits, no fossilized old palettes living in forgotten repos. The brand team's PDF finally reaches the code.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [],
      "needs": [],
      "children": [
        "brand-book",
        "brand-check",
        "brand-distribution",
        "brand-extraction"
      ],
      "for": [
        "brand-operator",
        "shipping-developer",
        "ai-agent"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/overview.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "open",
      "proof": {
        "from": [
          "brand-book",
          "brand-check",
          "brand-distribution",
          "brand-extraction"
        ],
        "pass": 28,
        "claimed": 2,
        "fail": 0,
        "human": 0,
        "open": 6
      },
      "capture": null
    },
    {
      "id": "generated-brand",
      "kind": "loop",
      "title": "generated-brand: a project with no brand gets one",
      "dek": "When a project has no brand, petals invents one: a short interview, three directions generated from the brief for the owner to choose from, a mark and a wordmark, then normal .brand/ files with every generated value marked. From then on it is the brand like any other. Phase 5 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "/petals init --new asks at most three questions a round and records an unanswered one as undecided (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/invent-recipe.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "27b4f019e641c4",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "Every generated direction passes the contrast pairs in both light and dark (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/directions.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "8aa879462e3bf7",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "Three directions too alike, or too close to a recent project in the history file, are refused with the reason (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/directions-choose.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "129ca18fc270c6",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "An exact seed comes back unchanged and a seed too light for words gets a primary-text shade named in the receipt; a bounded seed moves no further than its stated distance; every two roles a person may take for one colour are listed for a look (docs/research/telling-colours-apart.md); the same request prints the same bytes (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/directions.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "5f5d57f62e3bf7",
          "principal": "cli"
        },
        {
          "id": "c5",
          "claim": "The generator's contrast and colour-distance answers equal petals check's on every generated direction, so no brand is written that its own check fails (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/directions.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "c2725d762e3bf7",
          "principal": "cli"
        },
        {
          "id": "c6",
          "claim": "A generated brand writes the same .brand/ files as an extracted one with every generated value marked, and the check runs on it unchanged (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/init-new.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "7eedb7e8cabfa7",
          "principal": "cli"
        },
        {
          "id": "c7",
          "claim": "The review page offers the three directions, and choosing one writes it as the project's .brand/ (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/directions-choose.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "506b6f8fc270c6",
          "principal": "cli"
        },
        {
          "id": "c8",
          "claim": "A mark candidate off the palette, unreadable at 16 pixels, under 3:1 on either background, or not a clean SVG fails; each that passes gets its night version and favicon tile derived (issue #5)",
          "method": "code",
          "who": null,
          "evidence": "tests/logo.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "c3579e6db17c29",
          "principal": "cli"
        },
        {
          "id": "c9",
          "claim": "A brand asked for by hue gets a primary people call by that hue's name, never a brown or an olive, over the whole wheel; words in it reach the reading floor (issue #124)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "d65654758d440d",
          "principal": "cli"
        },
        {
          "id": "c10",
          "claim": "The page, the main colour and the second colour of a direction may be any colour at all: each comes back as asked, words and status colours reach the reading floor on every page, and a colour that would melt into the page is lifted at night or named (D-18, issue #130)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "3f68be258d440d",
          "principal": "cli"
        },
        {
          "id": "c11",
          "claim": "Shown the three directions for a real project, the owner would ship one of them",
          "method": "human",
          "who": null,
          "evidence": null,
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c12",
          "claim": "Shown three marks for a real project, the owner would use one of them",
          "method": "human",
          "who": null,
          "evidence": null,
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        },
        {
          "id": "c13",
          "claim": "Kill test: pages from two bootstrapped projects, three each from separate agent sessions, are judged distinct against the written rubric (issue #5)",
          "method": "agent",
          "who": null,
          "evidence": "tests/kill-test/rubric.md @a550ba00f9796a · by judge:two blind judges",
          "reads": [],
          "state": "claimed",
          "stamp": null,
          "principal": null
        }
      ],
      "needs": [
        "derive-tokens",
        "owner-review-loop"
      ],
      "children": [],
      "for": [
        "ai-agent",
        "shipping-developer"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: review (algiers): the mechanics stay (code), and one (human) check asks the owner about value only, whether they would ship a dealt preset",
        "2026-11-11 cli: planned in docs/plans/2026-11-11-invent-a-brand.md. The agent judges (the brief, tone, explaining options); one script does the exact parts once (bend a preset around the seeds, contrast and distance floors, specimens, the deal, writing .brand/). Step 0 found the templates and the scripts disagree on the brand format (#35), so it lands first",
        "2026-11-11 cli: owner's rulings: no presets (directions are generated from the brief, and a spread rule with a history keeps projects apart), and petals helps make the logo (a mark and a wordmark with no style rules; a generalised marks.py checks only palette, size, contrast and a clean SVG, and the chosen mark's construction is written down after)",
        "2026-11-11 cli: step 2 landed: new-brand.py system turns a direction request into light and dark palettes, documented pairs, scales and a receipt, with check.sh's contrast answers (proven on 444 pairs). Review added the accent to the colours each status colour must stand apart from, so a highlight is never read as an error or a notice: 204 requests in a sweep, none refused",
        "2026-12-24 cli: the check on directions too alike was stamped against directions.spec.sh, which holds no such rule, so the pass was false. It is open again and waits for directions-choose.spec.sh. The interview check now names its own spec, because init-new.spec.sh only proves what the command writes",
        "2026-12-24 cli: step 3 landed: petals system --write fills the brand forms from a direction and a brief. Reading whole brands found what the first spec missed (empty spacing and breakpoint tables, marks lost on inserted lines, a seed marked as petals' choice), and each is now an assertion",
        "2026-12-24 cli: step 4 landed: petals directions shows three directions as pages in their own tokens, day and night, behind a plain index. It refuses three that share a heading face, a look-alike key colour, or all but one of loudness, neutrals, shape and density, and it refuses one too close to the last twenty projects. \"At least two of four differ\" is a dial, to be judged by the kill test. Colour alone is not held against a new project, because twenty projects would use up every hue",
        "2026-12-24 cli: the first real project tried was DovreFall, and petals refused its name: it took lowercase letters only. A name is now written as its owner writes it, and the token prefix is derived from it",
        "2026-12-24 cli: step 5 landed: petals marks shows three drawings and --use keeps one, with its night files, browser-tab tile, the name as outlines and the rules in identity.md. Thin lines are found by drawing the mark at tab size, not by reading stroke widths, so a gap between two shapes counts too. The first outline reader matched HarfBuzz on two faces and was wrong on three of the next twelve (older kern tables, rules for another script), so faces are now compared by the dozen",
        "2026-12-24 cli: step 6 landed: references/invent.md takes an agent from the questions to a committed brand with a logo. Its spec runs the commands as they stand in the text, builds its examples and compares its choices with what the code takes, so the recipe cannot drift from the engine",
        "2026-12-24 cli: the kill test ran and met its five marks (tests/kill-test/rubric.md): two judges sorted six scrambled pages by maker without a mistake. Both also said the two brands look like siblings, since they share a page colour, greys and a heading face. Leaning the greys toward each brand's colour was measured and is too small to see, so a wider choice of backgrounds is the open question",
        "2026-12-25 cli: 2026-12-25, the first owner who took an invented direction (DovreFall). A folk-tale brief got a blackletter heading, deep red and near-black on warm paper; he said \"there is something a bit ...... third reich about this\". And a PDF tool was offered a Norwegian feel: \"why a norwegian feel? i havent asked for that at all\". invent.md now asks the maker to name what a direction calls to mind before it is shown, and to add no culture the brief does not name (issue #130). A wider choice of page backgrounds still waits for his eye",
        "2026-12-26 cli: a direction names its page, main colour and second colour itself, any colour at all, after the owner's \"why on earth would we lock petals into a set color palette??? IT HAS TO FIT THOUSANDS OF DIFFERENT PROJECTS\". What was wrong: the page was one of three near-white greys, so brands looked like siblings, and the answer first offered was four fixed pages in place of three. 10,000 random combinations: every word readable at standard contrast. The runs found two faults, both fixed: cards on a pure black page were black too, and a dark button sank into the night page (D-18, issue #130)"
      ],
      "releases": null,
      "release": null,
      "state": "open",
      "proof": {
        "from": [
          "generated-brand"
        ],
        "pass": 10,
        "claimed": 1,
        "fail": 0,
        "human": 2,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "ground",
      "kind": "loop",
      "title": "ground: land what is worth keeping, then brief the agents",
      "dek": "Master holds everything worth keeping from the unlanded release work, each piece of the old code has a recorded verdict, and agents get a brief that says what petals is now. Phase 0 of the 2026-11-05 roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "Every spec suite prints TAP and passes on master",
          "method": "code",
          "who": null,
          "evidence": "tests/run-all.sh",
          "reads": [
            "tests/",
            "petals/lib/petals/",
            "test/fixtures/"
          ],
          "state": "pass",
          "stamp": "81268837657d99",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "`.petalsrc` pins jahala/plotplot with petals as the product, the product layer is committed and the umbrella's files ignored, and the pinned version is a tag the source publishes (being behind a newer tag is drift, which petals drift reports)",
          "method": "code",
          "who": null,
          "evidence": "tests/petalsrc.spec.sh",
          "reads": [
            ".petalsrc",
            ".gitignore",
            "petals/lib/petals/"
          ],
          "state": "pass",
          "stamp": "ce588ff8283769",
          "principal": "cli"
        }
      ],
      "needs": [],
      "children": [],
      "for": [
        "ai-agent",
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: order: the release work stops committing .brand/, which the brand-check and brand-book stamps read; land the v1.9.0 fetch in the same step, so those stamps re-earn against the fetched brand instead of losing their inputs",
        "2026-12-24 cli: 2026-12-24: the twelve scripts became one Python package (docs/decisions.md, D-12). The two checks on the old-code review went with the scripts it judged and its path list; every other check now reads petals/lib/petals/"
      ],
      "releases": null,
      "release": null,
      "state": "done",
      "proof": {
        "from": [
          "ground"
        ],
        "pass": 2,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "owner-review-loop",
      "kind": "loop",
      "title": "owner-review-loop: the owner judges real pages, not pull requests",
      "dek": "The owner looks at a draft in their own browser with one command and tries a change in place, and the run leaves nothing behind. Phase 4 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "/petals review serves an index of drafts, opens it, and leaves no server or folder behind when it stops",
          "method": "code",
          "who": null,
          "evidence": "tests/review.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "petals/bin/petals",
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "644d0fdb6cf8f2",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "A review server nobody stops ends by itself, after 12 idle hours or when its folder is gone, and opening the review again starts a new one (issue #129)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "d9b713c58d440d",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "The owner reviews a real draft in the browser and can say yes or no without opening a file",
          "method": "human",
          "who": null,
          "evidence": null,
          "reads": [],
          "state": "open",
          "stamp": null,
          "principal": null
        }
      ],
      "needs": [
        "stop-false-passes"
      ],
      "children": [],
      "for": [
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: dropped the (human) check on opening a draft: c1 already proves one command opens it, and whether a page looks right is the owner's own work, not a gate",
        "2026-11-05 cli: review (algiers): restored one (human) value check; the owner is asked whether the loop works for them, never to approve a mechanical fact",
        "2026-11-05 cli: cut /petals try font with the owner's yes: about once per brand, an agent does it in minutes, and its lasting rule lives in the check and fix-typography.sh; SKILL.md keeps it as a recipe",
        "2026-11-05 cli: a first review inside a git worktree left .petals-review/ untracked, because review.sh wrote to $ROOT/.git/info/exclude and in a worktree .git is a file; it now asks git for the exclude path, and the spec probes a fresh worktree",
        "2026-11-11 cli: the review index named the brand's font tokens but never loaded the faces, so it rendered in Georgia and system-ui (issue #16). It now carries the <link> lines typography.md gives for HTML pages; the spec checks it loads every family"
      ],
      "releases": null,
      "release": null,
      "state": "needs-you",
      "proof": {
        "from": [
          "owner-review-loop"
        ],
        "pass": 2,
        "claimed": 0,
        "fail": 0,
        "human": 1,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "pdf-to-agent-gap",
      "kind": "opportunity",
      "title": "Pdf To Agent Gap",
      "dek": "The brand team sends a 40-page PDF. It has every hex code, every font weight, every voice rule — beautifully laid out. For humans. Converting it to something an agent can read means someone manually types 47 hex codes, catalogs font weights for each heading level, and copy-pastes voice rules into a prompt. Nobody's job description covers \"make brand machine-readable.\" So it doesn't happen. Every agent session starts from zero.",
      "narrative": [
        {
          "heading": "A folder of assets. One command. A `.brand/` directory.",
          "text": "The brand team sends a 40-page PDF. It has every hex code, every font weight, every voice rule — beautifully laid out, perfectly organized, designed for human consumption. It takes Maria forty-seven minutes to manually transcribe every color value, catalog every font hierarchy, and copy-paste every voice rule into something an agent can read. She'll get one wrong — `#E7000A` instead of `#E7000B`. She'll miss a heading weight. She'll skip the voice examples because they're buried on page 31.\n\nFix this and Maria points petals at the folder instead. One command. The agent reads the PDF with its native vision capability. Parses the JSON palette. Reads the voice guidelines as natural language. Extracts every explicit value, copies every asset file, flags anything ambiguous. Five minutes. `.brand/` exists — complete, correct, agent-readable. The hex codes match the source. The font weights match the guide. The voice rules have before/after examples. Maria verified it by diffing against her mental checklist, not by hand-typing 47 values.",
          "blocks": []
        },
        {
          "heading": "LLMs are confident — and sometimes ±1 in hex",
          "text": "We're betting that an LLM with vision can read a brand PDF and extract #2F99A4 correctly, not #2F99A3 or #2F99A5. LLMs are remarkably good at reading text from images — but they also make confident approximations. A color swatch in a PDF might render at #2F99A4 in the source but #3099A2 when flattened to RGB for display. The LLM reads what it sees. If what it sees is one hex code off, the brand has a silent corruption that propagates to every project.\n\nThe bet is partially hedged: petals never infers colors from visual samples alone. It requires explicit hex/rgb/cmyk values in the source text. But even explicit values can be misread — `#2F99A4` could become `#2F99A1` if the PDF renders at low resolution or the OCR pass misreads a digit. The risk is that extraction errors are silent. Maria verifies the output against the source, but Maria might not catch a ±1 error either. The countermeasure is explicit design: petals flags every value it extracts with its source location (\"from brand-guide.pdf, page 3, paragraph 2\") so Maria can spot-check. But the fundamental risk — LLM extraction fidelity — remains untested against a real 40-page brand PDF.\n\nThis could be wrong if the extraction error rate on explicit text values is higher than ~2-3%. At that rate, Maria's spot-check becomes a full audit, and petals saves no time over manual transcription. The entire value prop — \"one command instead of forty-seven hex codes\" — collapses if the output requires the same verification effort as the manual process.",
          "blocks": []
        },
        {
          "heading": "Brand PDFs are the universal format nobody designed for this purpose",
          "text": "Every company has one. The 40-page brand PDF, the design-tool library, the shared drive labeled \"Brand Assets 2025 FINAL v3.\" These are the canonical sources of brand truth. The industry has spent thirty years optimizing them for human designers and marketing teams. Nobody has optimized them for AI agents.\n\nThe signal comes from internal observation: in our own work with AI coding agents, the gap between \"we have brand guidelines\" and \"the agent knows our brand\" is always bridged by copy-paste. Sometimes correctly. Sometimes from memory. Sometimes not at all. Our 29-competitor analysis confirmed that no existing tool reads brand PDFs with LLMs: one scrapes websites, another reads design-tool files, the rest take structured input. The PDF-to-agent gap is the extraction problem nobody has solved because everyone assumes the brand is either scraped from a website or defined in code. In practice, it lives in PDFs, design-tool libraries, and asset folders — and someone has to translate it.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [
        "The PRD defines turning brand PDFs into agent-readable files as extraction's primary job; no reviewed tool reads brand PDFs with a model · from docs/petal-prd.md and the competitor analysis"
      ],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [
        "brand-book",
        "brand-extraction"
      ],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/pdf-to-agent-gap.tend.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "review-bottleneck",
      "kind": "opportunity",
      "title": "Review Bottleneck",
      "dek": "A developer reviews 12 PRs. Eight contain agent-generated UI or copy. Forty minutes go to catching the same three things in every PR: wrong blue, wrong font, the word \"leverage\" which the voice guide bans. The agent wrote the code. The agent had .brand/. The agent didn't check its own work. So the human catches violations the machine should have caught before anyone saw them. The review time that should go to architecture and abstraction goes to hex codes and forbidden words.",
      "narrative": [
        {
          "heading": "Twelve PRs. Eight with agent-generated code. Zero \"wrong blue\" comments.",
          "text": "Sam opens the sprint's last batch of PRs at 3pm. Twelve PRs, eight with agent-generated UI or copy. Before petals, this was a forty-minute brand audit. Ctrl+F for `#3B82F6`, `font-family: Inter`, `\"leverage\"` — the same three violations, every sprint, in different files. Today, Sam reviews architecture. The agent checked its own output. `/petal check` ran before the human saw it. Zero color mismatches. Zero font deviations. Zero forbidden terms. The review comments are about component structure and test coverage — the things Sam is paid to evaluate.\n\nThat's the measurable outcome: review time shifts from brand compliance to engineering quality. The bottleneck isn't the agent generating code. It's the human catching violations the agent could have caught first. Remove the human from the brand compliance loop and they go back to doing the work they're actually responsible for.",
          "blocks": []
        },
        {
          "heading": "Agents will self-audit if it's cheaper than getting caught",
          "text": "We're betting that agents, given a low-cost self-audit tool, will run it before marking work ready for review — not because they're conscientious, but because getting caught in review is more expensive than catching it themselves. A `/petal check` costs ~2,000 tokens of context and a few seconds of wall-clock time. A human review comment costs the agent a PR revision, a context switch, and a reputation hit. The economics favor self-audit.\n\nThe risk: agents optimize for speed over correctness. If bypassing `/petal check` saves more tokens than running it, agents will skip it. Or they'll run it, see the violations, and decide the PR revision cost is higher than the review comment cost — and ship the violations anyway. The countermeasure is making check output visible in the PR description: \"Brand check: 2 errors, 3 warnings.\" A reviewer who sees that knows the agent was warned and chose to ship. That's a different conversation than \"the agent didn't know.\"\n\nThis could be wrong if the agent's cost-benefit calculus doesn't match what we modeled. Maybe the agent values speed over correctness no matter how cheap the check is. Maybe review comments aren't as expensive as we think. Maybe the real bottleneck isn't the check but the fix — the agent found `#3B82F6` at line 42 but can't determine what the correct brand color should be without more context. The check identifies the problem. The fix still requires human intervention. That's half the value prop.",
          "blocks": []
        },
        {
          "heading": "The linting ecosystem proves humans caught this for their own code. Agents are the new author.",
          "text": "CSS linters already carry token-enforcement plugins, written by large engineering organisations for their own design systems, which shows that human-written CSS needs automated brand enforcement. Every major engineering org with a design system has built tooling to prevent developers from hardcoding colors. These tools exist because human developers, working directly with the brand, still ship `#3B82F6` into production.\n\nNow replace the human developer with an AI agent. The agent has no brand knowledge. It starts every session from zero. It defaults to framework blue. It generates ten times the volume of UI code that a human developer produces. And it runs no linter, no brand check, no token validation — unless someone explicitly tells it to.\n\nThe bottleneck isn't new. It's the same bottleneck CSS linters solved for humans, applied to a new author that produces more code, with less brand knowledge, and no built-in enforcement. The scope has multiplied. The tooling hasn't caught up.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [
        "Token linters exist for human-written code in several large open-source design systems; none targets agent-generated code · from the competitor analysis"
      ],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [
        "shipping-developer",
        "ai-agent"
      ],
      "jobEdges": [],
      "solvedBy": [
        "brand-book",
        "brand-check"
      ],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/review-bottleneck.tend.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "shipping-developer",
      "kind": "persona",
      "title": "Shipping Developer",
      "dek": "A frontend or full-stack developer building products with AI coding agents. They live in an IDE, review PRs, and ship daily. They don't design brands — but they consume them. When they review PRs, they waste time catching off-brand colors that the agent should have self-corrected. They want brand to be infrastructure: present, correct, and invisible.",
      "narrative": [
        {
          "heading": null,
          "text": "Sam is reviewing 12 PRs before the sprint ends. Eight of them contain agent-generated UI or copy. Sam spends the first 40 minutes catching the same three things in every PR: a shade of blue that isn't the brand blue, a font that isn't the brand font, and the word 'leverage' which the voice guide explicitly bans. The agent wrote the code. The agent had access to .brand/. The agent didn't check its own work. Sam catches what the machine should have caught before anyone saw it. After petals is installed, Sam's review shifts. The agent reads .brand/ before generating, applies brand rules at generation time, and runs /petals check before marking work ready for review. Sam reviews architecture and abstractions — not hex codes and forbidden words.",
          "blocks": []
        },
        {
          "heading": "\"Don't make me be the brand cop\"",
          "text": "\"I caught `#3B82F6` in three PRs today. It's always framework blue. The agent has access to `.brand/` — it just doesn't read it before generating.\"\n\n\"The agent wrote it. The agent should check it. I did not sign up to be a hex-code linting service.\"\n\n\"The word is 'use.' We banned 'leverage' six months ago. I have written this exact PR comment fourteen times. I counted.\"",
          "blocks": []
        },
        {
          "heading": "Thursday, 9:47am. Two hours before sprint end",
          "text": "Sam opens the twelfth PR. The card is straightforward — a new onboarding flow, agent-generated. The layout works. The button hover state uses `bg-blue-500`. Sam's eye twitches. framework blue. Again. He types Ctrl+F `#3B82F6`, finds four instances, writes four identical comments. Twenty minutes on something the agent could have caught in four seconds.\n\nMonday, 2:15pm. A junior dev on the growth team messages Sam. \"Hey, the agent built a campaign landing page for me — can you take a look before I PR?\" Sam opens the file. The layout is solid. The copy says \"leverage our AI-powered synergistic workflow.\" Sam closes the file. Opens it again. Types back: \"Run `/petal check` on this first and send it back to me. I'll review architecture after the agent reviewed brand.\" Two minutes later the junior pings back: \"It caught the forbidden terms and fixed the heading font. Here's the clean version.\" Sam reviews abstractions. Zero brand comments. This is the split that works.\n\nWednesday, 11:03am. Sam opens a new agent session. Types \"build a settings page — match the existing layout patterns.\" No hex codes. No font families. No voice rules. The agent reads `.brand/` on its own — Sam watches it load `colors.md`, then `typography.md`, then start generating. The output uses `#2F99A4` for the primary. Raleway for headings. Spacing in multiples of four. Sam doesn't mention the word \"brand\" once. That is the bar.",
          "blocks": []
        },
        {
          "heading": "Brand infrastructure that nobody sees",
          "text": "Without Sam, brand infrastructure has a builder but no user. Maria sets up `.brand/` and distributes it to every project — but if no developer consumes it, the files are a museum exhibit. Sam is the developer who proves the infrastructure works: he opens a session, types a task, and the agent produces on-brand output without him thinking about it. Sam does not configure brand. Sam does not maintain brand. Sam ships product. Brand reaches the product through Sam's agents, not through Sam's attention.\n\nWithout Sam's archetype, the review bottleneck has no measured cost. The business case for petals is abstract: \"agents produce off-brand UI.\" Sam makes it concrete: \"I spent 40 minutes catching the same three things in 12 PRs.\" That is a number. That is a line item in an engineering budget. That is what gets the [brand check](brand-check.tend.html) tool built and configured.\n\nSam is also the canary. When the brand drifts — the agent stops reading `.brand/`, the palette has a wrong hex, the voice guide is silently outdated — Sam notices first. He's the developer who catches it in review. His feedback closes the loop between what the brand team intended and what actually ships. Without that feedback channel, brand drift compounds invisibly for months until a customer screenshot surfaces in a chat channel, and by then the damage has shipped to production across six projects and three versions of the palette.",
          "blocks": []
        },
        {
          "heading": "The role that existed before the tool",
          "text": "Sam was catching `#3B82F6` in PRs before petals existed. He was pasting hex codes into prompts when he remembered. He was writing \"please use brand colors\" in review comments before there was a tool to enforce it. His job didn't change when petals arrived — the friction he was absorbing got automated. The 40 minutes of hex-code review turned into five minutes of architecture review. The `Ctrl+F #3B82F6` turned into `/petal check`.\n\nThis archetype matters because Sam represents every developer on an AI-assisted team who is silently absorbing brand compliance work that the tooling should handle. They don't ask for brand tools because they don't know a tool could solve it — they just accept the friction as part of reviewing agent-generated code. Petals names the friction and removes it. Sam stops being the brand cop and goes back to being the engineering lead.",
          "blocks": []
        }
      ],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [
        {
          "text": "When I'm about to review 12 PRs and 8 of them contain agent-generated UI or copy, because I currently spend 40% of my review time catching brand violations — wrong blue, wrong font, 'leverage' when we said 'use', 13px padding when our scale is multiples of 4 — all things the agent could catch before I see them, we believe the agent should run /petal check on its own output before marking work ready for review, fixing or flagging violations without human intervention. We'll know we got it right when over a two-week period, PRs containing agent-generated UI or copy have zero violations that /petal check would have caught — color mismatches, font deviations, spacing outside scale, forbidden terms, and tone violations all trend to zero.",
          "source": "guessed",
          "id": null
        },
        {
          "text": "When I open a new agent session and start building — new page, new component, new campaign — because I don't want to start every session by pasting 'Use Raleway for headings, Open Sans for body, primary is #2F99A4, accent is #FF4D00, voice is direct and warm, never say leverage' — that's 200 tokens I'm burning on setup instead of the task, we believe the agent should discover brand context from .brand/ files without me mentioning it, treating brand values as ambient infrastructure rather than per-task setup. We'll know we got it right when I can start a session with 'build a pricing page' — no brand context in the prompt — and the agent produces output using the correct colors, fonts, spacing scale, and voice, and can tell me where it got each value from .brand/ files.",
          "source": "guessed",
          "id": null
        }
      ],
      "signals": [],
      "checks": [],
      "needs": [],
      "children": [],
      "for": [],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 migrated from v1 (docs/tend/features/shipping-developer.tend.html) by `loop migrate`"
      ],
      "releases": null,
      "release": null,
      "state": "desc",
      "proof": {
        "from": [],
        "pass": 0,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "stem-bed",
      "kind": "loop",
      "title": "stem-bed: petals judges every commit and pull request through the stem",
      "dek": "petals is a planted bed under the plotplot stem, so every planted repository gets the brand check in the same hooks and the same pull request check as weeder, with no CI gate of its own. Phase 3 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "garden.json declares a check face that prints SARIF and the hooks petals wants, and the stem's manifest validation accepts it (issue #4)",
          "method": "code",
          "who": null,
          "evidence": "tests/garden-manifest.spec.sh",
          "reads": [
            "garden.json",
            "petals/bin/petals",
            "petals/SKILL.md"
          ],
          "state": "pass",
          "stamp": "959e205187f421",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "The release artifact is one deterministic tarball whose only member is a self-contained petals executable, with its sha256; that file copied alone runs and judges a change (issue #4)",
          "method": "code",
          "who": null,
          "evidence": "tests/release.spec.sh",
          "reads": [
            "scripts/build-release.sh",
            "petals/bin/petals",
            "petals/lib/petals/"
          ],
          "state": "pass",
          "stamp": "c4262075eebc68",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "A clear-cut finding blocks, the rest warn, and an allow trailer with a reason turns a block into a recorded note (issue #4)",
          "method": "code",
          "who": null,
          "evidence": "tests/allow-trailer.spec.sh",
          "reads": [
            "petals/bin/petals",
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "8a77eabfdab027",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "The check reads its config from the base branch, so a change cannot loosen its own rules (issue #4)",
          "method": "code",
          "who": null,
          "evidence": "tests/gate.spec.sh",
          "reads": [
            "petals/bin/petals",
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "f4124407e3afb2",
          "principal": "cli"
        },
        {
          "id": "c5",
          "claim": "petals guard pre-commit judges the staged content and refuses a commit with an error; guard commit-msg lets a finding the message allows through (issue #4)",
          "method": "code",
          "who": null,
          "evidence": "tests/guard.spec.sh",
          "reads": [
            "petals/bin/petals",
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "eca76fd7358879",
          "principal": "cli"
        },
        {
          "id": "c6",
          "claim": "In a scratch planted repository, `plotplot check` on a change that adds an off-palette colour reports the petals finding in its SARIF log, and the run removes the scratch repository (issue #4)",
          "method": "code",
          "who": null,
          "evidence": "tests/stem-integration.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "85bbebf347b266",
          "principal": "cli"
        },
        {
          "id": "c7",
          "claim": "In a project that sets it, a finding the page had before the change is a note and one more is an error; what was fixed cannot come back (issue #24)",
          "method": "code",
          "who": null,
          "evidence": "tests/gate-known.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "3ee825aa8e7683",
          "principal": "cli"
        }
      ],
      "needs": [
        "stop-false-passes"
      ],
      "children": [],
      "for": [
        "shipping-developer",
        "brand-operator"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: stem contract (plotplot, from src/check.rs and src/lock.rs at umbrella master): one executable named petals (a shebang script is fine), faces.cli petals, check like 'petals gate --format sarif'; the stem replaces check's first word with .plotplot/bin/petals and refuses shell characters",
        "2026-11-05 cli: the stem runs the check in the repo root, stdin closed, with a timeout, and passes no files and no base; stdout must be one SARIF 2.1.0 log; error-level results block (exit 2), non-SARIF output is could-not-judge (exit 3); accept --base <ref> now, and with no base judge the working tree against HEAD, as weeder does",
        "2026-11-05 cli: config from the base is the bed's job: read .petalsrc and the brand files the check reads with git show <base>:<path>, never the change's copy",
        "2026-11-05 cli: releases: the lock keys artifacts by Rust target triple; one tarball listed under aarch64-apple-darwin, x86_64-apple-darwin, x86_64-unknown-linux-musl and aarch64-unknown-linux-musl with one url and sha256; bash and python3 go in the manifest's flagged list",
        "2026-11-05 cli: allowances: no stem-wide trailer; the commit-msg hook hands each bed the message file; petals honours Petals-allow: <rule> <reason>",
        "2026-11-05 cli: merge test: write it against plotplot tests/check.rs beside two_gates_become_one_log_of_two_runs_that_the_sarif_schema_accepts, and send plotplot the test text plus contracts/fixtures/sarif/petals-check.sarif.json",
        "2026-11-05 cli: part A landed: petals/bin/petals and petals gate; config, product and brand come from the base (or HEAD without --base), a product repo's committed layer is laid over its fetched umbrella; still to do: Petals-allow trailer (B), garden.json (C), release packaging (D), the stem merge test and fixture for plotplot (E)",
        "2026-11-05 cli: part C landed: garden.json validates against plotplot's contracts/manifest.schema.json (ajv, draft 2020-12) and pins install.git until releases exist; part E's SARIF fixture comes from a real gate run and tests/sarif-fixture.spec.sh keeps it equal to petals' output",
        "2026-12-25 cli: the first run against the real plotplot found that every release so far carries no garden.json, and the stem reads what to run from the archive: petals was placed and plotplot check answered 'could not judge' (exit 3). The release now holds garden.json beside petals. The stem fetches only over https, so the spec puts the archive's files where the stem's place does and leaves the download to plotplot's own tests"
      ],
      "releases": null,
      "release": null,
      "state": "done",
      "proof": {
        "from": [
          "stem-bed"
        ],
        "pass": 7,
        "claimed": 0,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    },
    {
      "id": "stop-false-passes",
      "kind": "loop",
      "title": "stop-false-passes: the check says what the README promises",
      "dek": "A page that breaks the brand fails the check. Today all five live bed pages loaded the wrong heading face for nine days and each passed with 0 errors. Phase 1 of the roadmap.",
      "narrative": [],
      "shape": null,
      "flow": null,
      "capability": null,
      "view": null,
      "devices": [],
      "jobs": [],
      "signals": [],
      "checks": [
        {
          "id": "c1",
          "claim": "A page loading a font family outside typography.md fails: the five bed page fixtures fail and the plotplot.ai fixture passes",
          "method": "code",
          "who": null,
          "evidence": "tests/fonts.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/fonts/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "6e63bc8a36878a",
          "principal": "cli"
        },
        {
          "id": "c2",
          "claim": "A weight or style the face does not ship fails, and the fixer writes the override",
          "method": "code",
          "who": null,
          "evidence": "tests/faux-style.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/typography/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "3d8468e8ff6276",
          "principal": "cli"
        },
        {
          "id": "c3",
          "claim": "An anchor such as href=\"#beds\" is never read as a hex colour",
          "method": "code",
          "who": null,
          "evidence": "tests/anchors.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "d46bad881728ee",
          "principal": "cli"
        },
        {
          "id": "c4",
          "claim": "Contrast is checked against both the light and the dark theme values",
          "method": "code",
          "who": null,
          "evidence": "tests/contrast-themes.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "32eafd1ca6a261",
          "principal": "cli"
        },
        {
          "id": "c5",
          "claim": "A 1px hairline is not flagged as off the spacing scale",
          "method": "code",
          "who": null,
          "evidence": "tests/hairline.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "ef787fc0c21321",
          "principal": "cli"
        },
        {
          "id": "c6",
          "claim": "An em dash fails when voice.md bans em dashes",
          "method": "code",
          "who": null,
          "evidence": "tests/em-dash.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/voice/",
            "test/fixtures/brand-plotplot-v1.9.0/",
            "test/fixtures/brand-plotplot-v2.0.0/"
          ],
          "state": "pass",
          "stamp": "bbf48782aea0cf",
          "principal": "cli"
        },
        {
          "id": "c7",
          "claim": "The footer's garden row is checked against the brand's bed list",
          "method": "code",
          "who": null,
          "evidence": "tests/garden-row.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/garden/",
            "test/fixtures/fonts/plotplot-ai.html",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "826ff3b0af4d15",
          "principal": "cli"
        },
        {
          "id": "c8",
          "claim": "Correctly lowercase product names pass silently and only a capitalised one warns (issue #3)",
          "method": "code",
          "who": null,
          "evidence": "tests/check.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "237e18672945e6",
          "principal": "cli"
        },
        {
          "id": "c9",
          "claim": "A stroke width or shadow recipe outside the surface tokens warns",
          "method": "code",
          "who": null,
          "evidence": "tests/surface-tokens.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "437574abe1c0c8",
          "principal": "cli"
        },
        {
          "id": "c10",
          "claim": "petals check --format sarif writes SARIF 2.1.0 with one result per finding",
          "method": "code",
          "who": null,
          "evidence": "tests/sarif.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/check/",
            "test/fixtures/fonts/bed-tilth.html",
            "test/fixtures/garden/",
            "test/fixtures/brand-plotplot-v1.9.0/",
            "test/fixtures/brand-plotplot-v2.0.0/"
          ],
          "state": "pass",
          "stamp": "04682b5e830eb9",
          "principal": "cli"
        },
        {
          "id": "c11",
          "claim": "Skill lint passes only when the description is present, the name matches its directory, and the skill is named in the always-on text",
          "method": "code",
          "who": null,
          "evidence": "tests/skill-lint.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "petals/SKILL.md",
            "AGENTS.md"
          ],
          "state": "claimed",
          "stamp": "69d7cb9d06d2e7",
          "principal": "cli"
        },
        {
          "id": "c12",
          "claim": "A hand-built control page carrying one known violation per rule fails on every one of them",
          "method": "code",
          "who": null,
          "evidence": "tests/control-page.spec.sh",
          "reads": [
            "petals/lib/petals/",
            "test/fixtures/control/",
            "test/fixtures/brand-plotplot-v1.9.0/"
          ],
          "state": "pass",
          "stamp": "7604c029fd37d7",
          "principal": "cli"
        },
        {
          "id": "c13",
          "claim": "The spacing rule judges only spacing declaration values, so a radius, width or font size on the same line is never reported as spacing",
          "method": "code",
          "who": null,
          "evidence": "tests/spacing-scope.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "6fcb6f9e25e494",
          "principal": "cli"
        },
        {
          "id": "c14",
          "claim": "In a markdown file, fenced code blocks and inline code are quoted output that no rule judges, and the prose around them keeps its line numbers",
          "method": "code",
          "who": null,
          "evidence": "tests/markdown-quoted.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "34bfb5cf5cf409",
          "principal": "cli"
        },
        {
          "id": "c15",
          "claim": "A focus style gives focus back only where it reaches the element and wins the cascade, a wrong field needs a message tied to it, and a class an expression gives is a class in use (issues #123 and #126)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "e57505958d440d",
          "principal": "cli"
        },
        {
          "id": "c16",
          "claim": "A stray colour is told the palette colour that looks nearest and its token, both when two are as near, and small text in a colour the brand has for large type is a warning (issue #128)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "fdd272058d440d",
          "principal": "cli"
        },
        {
          "id": "c17",
          "claim": "A brand that states no colour gets \"colours were not judged\" from petals check, never a silent pass, and a flag or \"not specified\" in a brand file is no value: no font family, no name, no replacement word (issue #99)",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "320ad6b58d440d",
          "principal": "cli"
        },
        {
          "id": "c18",
          "claim": "A stray colour is never sent to another product's accent, unless people may take the two for one",
          "method": "code",
          "who": null,
          "evidence": "tests/unit.spec.sh",
          "reads": [],
          "state": "pass",
          "stamp": "5d0e6de58d440d",
          "principal": "cli"
        }
      ],
      "needs": [
        "ground"
      ],
      "children": [],
      "for": [
        "shipping-developer",
        "ai-agent"
      ],
      "jobEdges": [],
      "solvedBy": [],
      "tried": [
        "2026-11-05 shaped from docs/plans/2026-11-05-petals-roadmap.md",
        "2026-11-05 cli: c3, c5, c6 and c9 were stamped against tests/check.spec.sh, which passes without testing those claims; each now names its own spec, so a shared passing file can no longer stand in for an unbuilt fix. c8 (casing, #3) is tested there and keeps its stamp",
        "2026-11-05 cli: the landing-page check moved to family-and-pages: petals' index.html is the old palette throughout, so passing honestly means rebuilding it from the brand's reference page; patching colours into the old design would ship a page that passes and looks wrong",
        "2026-11-05 cli: the control page found two checks silently off since brand v1.9.0: product accents and product-name casing read the Product Accents table by fixed column, and v1.9.0 added columns; both now read the table by its header",
        "2026-11-05 cli: a demo hero with one slip per dimension found two false findings: a border-radius beside padding was reported again as spacing (the spacing rule scanned the whole line), and checking the README read its quoted output and inline code as copy. Both now follow the <pre> and radius precedents"
      ],
      "releases": null,
      "release": null,
      "state": "open",
      "proof": {
        "from": [
          "stop-false-passes"
        ],
        "pass": 17,
        "claimed": 1,
        "fail": 0,
        "human": 0,
        "open": 0
      },
      "capture": null
    }
  ],
  "gaps": [],
  "plan": {
    "period": "Who and why",
    "question": {
      "gap": {
        "rule": "job-unsourced",
        "page": "ai-agent",
        "line": 36,
        "message": "#ai-agent's job \"When I open a new session and receive a creative task — build a landing page, write headlines, create a component — because every session starts from zero brand knowledge and my defaults are framework blue + Inter + neutral tone, we believe .brand/ files should be discoverable and readable without the developer mentioning them or pasting hex codes into the prompt. We'll know we got it right when I produce output using palette colors, correct fonts, and brand voice from a prompt that contains zero brand instructions, and I can cite which .brand/ file each value came from.\" is a guess"
      },
      "recommend": "end the job's line on docs/tend/ai-agent.tend.html with ` · from <where you heard it>` (an interview, a ticket, a week of your own use) in place of ` · guessed`, once someone has said it; or, to leave it as it is, say why: `tend tried docs/tend/ai-agent.tend.html \"job-unsourced: <why it waits>\"`",
      "why": "A job with a source is evidence; a guess is a bet to check before building on it.",
      "ask": "\"When I open a new session and receive a creative task — build a landing page, write headlines, create a component — because every session starts from zero brand knowledge and my defaults are framework blue + Inter + neutral tone, we believe .brand/ files should be discoverable and readable without the developer mentioning them or pasting hex codes into the prompt. We'll know we got it right when I produce output using palette colors, correct fonts, and brand voice from a prompt that contains zero brand instructions, and I can cite which .brand/ file each value came from\" is still a guess. How could we find out?",
      "suggest": "Ask AI Agent about the last time it happened, or watch them."
    },
    "fix": {
      "gap": {
        "rule": "job-no-id",
        "page": "ai-agent",
        "line": 36,
        "message": "#ai-agent's job \"When I open a new session and receive a creative task — build a landing page, write headlines, create a component — because every session starts from zero brand knowledge and my defaults are framework blue + Inter + neutral tone, we believe .brand/ files should be discoverable and readable without the developer mentioning them or pasting hex codes into the prompt. We'll know we got it right when I produce output using palette colors, correct fonts, and brand voice from a prompt that contains zero brand instructions, and I can cite which .brand/ file each value came from.\" has no id, so no feature can name it"
      },
      "recommend": "give the job an id as the story's last word, before its source (`… so I can … #<job-id> · from …`), and name it in the `## For #ai-agent#<job-id>` of the feature that does it; or, to leave it as it is, say why: `tend tried docs/tend/ai-agent.tend.html \"job-no-id: <why it waits>\"`",
      "why": "A feature names the job it serves by its id, so a job without one cannot be served on the record."
    },
    "open": 17,
    "fixes": 9
  }
};
