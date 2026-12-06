# de-ai-text

![de-ai-text: an agent skill that removes the signs of AI writing](https://individuation.dev/projects/de-ai-text/share-card.png)

An agent skill for [Claude Code](https://claude.com/claude-code) that finds and removes the patterns that mark machine-generated prose, without flattening a voice that is already good.

It draws on Wikipedia's ["Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), 2026 research on newer models, and other open de-slop projects. Newer models have mostly dropped "delve" and the em-dash, so the skill leads with the habits that survive model updates: contrast framing ("less like X and more like Y"), staged run-ups ("Here's the thing"), announced significance ("this matters because"), staccato fragments, mannered metaphors ("does the heavy lifting"), and the 2026 vocabulary ("quietly," "steady," "dependable"). The older tells are still covered. The skill scans with grep recipes, judges each hit against legitimate domain usage, fixes the genuine tells without flattening the author's voice, and verifies with a re-scan.

The aim is prose a knowledgeable human would plausibly have written. The skill is explicit about the two failure modes: shipping obvious tells, and over-correcting into bland mush.

More about the skill: [individuation.dev/projects/de-ai-text](https://individuation.dev/projects/de-ai-text/).

## Install

With the [skills CLI](https://skills.sh) (works for Claude Code, Cursor, Codex, and others):

```bash
npx skills add ChrisThoma/de-ai-text
```

Or clone directly into your Claude Code skills directory:

```bash
git clone https://github.com/ChrisThoma/de-ai-text.git ~/.claude/skills/de-ai-text
```

Or for a single project, clone into `.claude/skills/de-ai-text` inside the repo.

## Use

In Claude Code, invoke it directly:

```
/de-ai-text path/to/file-or-dir
```

Or just ask in natural language; the skill triggers on phrases like "de-AI this," "remove AI tells," "does this sound like AI," "de-slop," or "make this read human."

## What it does

1. **Scan** the target with grep recipes; get counts, not vibes.
2. **Judge** each hit: genuine tell, or legitimate domain usage? ("Leverage" as a bargaining chip stays; "leverage synergies" goes.)
3. **Fix** with meaning-preserving rewrites (em-dash asides fold into the sentence or become parentheses, clause joins get restructured or split into sentences, AI-vocabulary words become the plain word that means it).
4. **Verify** by re-scanning to zero and re-reading passages aloud.
5. **Report** counts before and after, what changed, and what was deliberately kept.

See [SKILL.md](SKILL.md) for the full method.

## License

[MIT](LICENSE)
