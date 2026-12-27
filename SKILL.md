---
name: de-ai-text
description: >-
  Use to audit and clean text so it reads as a knowledgeable human wrote it.
  Covers what to look for in current and older model output (guided by
  Wikipedia's "Signs of AI writing" and 2026 research on newer models), how to
  scan for the markers, how to fix them while keeping a good voice, and how to
  verify. Works on any prose in any project (course text, docs, articles,
  READMEs, emails). Trigger phrases: "de-AI this", "remove AI tells", "does
  this sound like AI", "AI speak", "de-slop", "make this read human", "check
  for signs of AI writing".
---

# De-AI text

Make text read as if a knowledgeable human wrote it: find the patterns that mark machine-generated prose and remove them, keep the meaning, and keep any voice that is already good.

## What changed with newer models

The classic tells are fading. Measured from each model family's earliest model to its latest, "delve," "crucial," "it's important to note," "at its core" and the "not X, it's Y" reveal fell 41-86%. GPT and Gemini rarely use em-dashes now, and Claude and Gemini rarely produce curly quotes. A 2026 model's prose can pass the old word lists and still read as machine-written, because the habits moved:

- **Structure outlasts vocabulary.** Contrast framing, staged run-ups, one-line closers and tidy rhythm survive every model release. Word lists change every release. Clear the structural tells first.
- **New words replaced the old ones.** "Crucial" and "vibrant" gave way to "matters," "quietly," "steady," "deliberate," "dependable," "practical," "meaningful."
- **Newer models write denser and more mannered prose**: longer sentences, fewer paragraph breaks, and metaphor where a literal phrase exists ("a dial worth turning" for "a parameter worth varying").
- **Each model family has its own fingerprint.** Recent Claude leans on "less like X and more like Y" and "matters because." GPT leans on "the X is not simply," "distinction matters" and hedged "may provide." Gemini leans on "is not just a X, it is," "ultimately," "furthermore," "incredibly," and drops contractions.

Sources, for re-fetching when the list needs refreshing: Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (updated through 2026, with word lists by era), Graphite's [AI Tells](https://graphite.io/five-percent/research/ai-tells) study (Sept 2026: per-model phrase ratios against human text) and its [Opus 5.5 update](https://graphite.io/research/ai-tells-opus-5-5-update) (Oct 2026), [blader/humanizer](https://github.com/blader/humanizer), [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing), [theclaymethod/unslop](https://github.com/theclaymethod/unslop), and Anthropic's prompting guide on mannered prose.

Aim for the middle between two failures: shipping tells, and editing so hard that the voice, the domain triads and the second-person teaching tone go flat. Both read as machine output.

## Method (in order)

1. **Scan** the target with the recipes below. Get counts.
2. **Judge** each hit: genuine tell, or legitimate usage? Most false positives come from skipping this. See "Tell vs. legitimate."
3. **Fix** the genuine tells with the conventions below, preserving meaning and rhythm.
4. **Structural pass.** Re-read the whole piece once for the things grep can't see: rhythm, stated morals, tidy endings, restated points, over-structure. Do this as its own pass after the surface pass; checking one aspect at a time catches far more than one combined read.
5. **Verify**: re-scan, check that no fact was lost, and scan your own edits for the new-register tells (see Verify).
6. **Report** honestly. If the text was already clean, say so and return it unchanged.

Stop after two editing passes. A third pass is polishing, and over-polished text turns uniform, which is its own tell.

## What to look for

Ordered by how well each tell survives model updates. Each one is a tell only after you judge it; clusters are strong evidence, a single hit is weak.

### 1. Contrast and staging (strongest, still common in 2026 output)

- **Definition by contrast**, in all its forms: "not just X but Y," "it's not X, it's Y," "the X is not simply Y," "less like X and more like Y," "rather than merely," "Y rather than X," the split form ("This doesn't mean X. It means Y."), the stranded auxiliary ("The tool died; the data didn't."), negation chains ("No fluff, no filler, no jargon."), and stacked concessions ("Not always. Not perfectly."). Also contrast pairs where the second half was invented for symmetry ("false precision rather than genuine accuracy").
- **Staged run-ups**: "Here's the thing," "Here's why," "The catch?", "The kicker:", "The best part:", "Honestly?", "The truth is," "Let me be clear," "Plot twist:".
- **Teaser lead-ins** that announce the next part instead of starting it: "Here is what we learned," "Here's what you should know," "Here's how it works," "Let's break it down." Start the next part instead.
- **Setup and turn**: a positive sentence followed by its reversal for effect. "It was a good ritual. It was also, we eventually realized, a surprisingly expensive one." Say the point once ("The standup cost more than it looked.").
- **Audience sweeps**: "Whether you're X or Y," "for beginners and experts alike." The cousin of "from X to Y."
- **Colon reveals**: "The result: a 40% drop." A colon that builds suspense instead of introducing a list or definition.
- **Announced significance**: "matters because," "the distinction matters," "this matters more than it sounds," "worth naming," "this is the interesting part," "here's where it gets clever," "the part most people miss," "what nobody tells you," "that's not nothing," "sit with that."
- **One-line closers that restate**: "That's the real win." "Read that again." "Let that sink in." A one-line paragraph after a section that repeats what it just said. A warm-up line under a heading that repeats the heading.
- **Narrated candor**: "I want to be upfront," "two caveats I'd rather flag now," "the line I keep coming back to."
- **Rhetorical questions as transitions**, and the self-answered volley: "Is it fast? Yes. Is it cheap? Also yes."
- **False concessions**: "While X is impressive, Y remains a challenge," and "Despite its X, it faces challenges," ending on a hopeful note.

### 2. Rhythm

- **Staccato fragments**: runs of three or more sentences of five words or fewer ("No prior. No nostalgia. Just output."). Dramatic fragmentation and punch closers ("Adapt or fall behind.").
- **Same-opener runs**: three or more sentences starting with the same word or skeleton ("A cart is an object. A chat room is an object. A user is an object.").
- **Uniform sentence and paragraph lengths.** Machine text varies sentence length less than human text. Three sentences of matching length in a row is worth breaking.
- **Rule of three**: manufactured parallel triples. Real domain triads (kick/snare/hat) are fine.
- **Dense walls** with few paragraph breaks, the newer-model failure on the opposite side from bullet-everything.

### 3. Mannered and abstract prose

- **Metaphor where a literal phrase exists**: "load-bearing," "does the heavy lifting," "earns its keep," "moves the needle," "a dial worth turning," "buckles under its own weight," "the north star," "X solves this," "watch it light up." Keep a metaphor the writer builds on or returns to.
- **False agency and transformation verbs**: "the complaint becomes a fix," "a decision emerges," "the culture shifts," "the risk becomes real." Name who did what.
- **Vague declaratives**: "The picture changed." "The reasons are structural." "The stakes are high." "The implications are significant." Name the reason, the stake, the implication.
- **Invented concept labels**: "a coordination tax," "the supervision paradox," "exact-head checks." Use plain words, or define the term where it first appears if the text really needs it.
- **Borrowed insider shorthand**: the clipped word a practitioner would use, dropped into copy for a general reader to sound like one of them. Guitar copy says "the neck" for the fretboard, "the changes" for the chords and "chops" for technique; fitness copy says "reps" for practice of any kind; startup copy says "ship" for finish. Common in app listings and social posts. The signs: the plain word never appears, the piece is for beginners, or the same shorthand turns up in every competitor's copy.
- **Moral adjectives on things**: "an honest shape," "a faithful representation," "flagged honestly."
- **Vague association**: "associated with," "in connection with," "connected to," "particularly associated with." Wikipedia lists this among the most common new tells as of October 2026.
- **Copula avoidance**: "serves as," "stands as," "functions as," "marks," "represents" where "is" says it.

### 4. Inflation and hedging

- **Significance templates**: "is a testament to," "plays a vital role," "setting the stage for," "a key turning point," "indelible mark," "shaped conversations about," "rich history."
- **Tradeoff denial**: "without sacrificing," "without losing," "without compromising," "without requiring." Check whether the claim is true; usually something was sacrificed.
- **Stacked hedges**: "could potentially," "may eventually," "may help provide." Keep one qualifier, and keep every hedge that carries real uncertainty.
- **Source-availability hedges**: "not widely documented," "does not establish," "should not be confused with," "maintains a low profile."
- **Weasel attribution**: "experts say," "studies show," "many believe," with no source.
- **Unearned intensity**: "every single," "arguably the most," "the single most," "incredibly," "profound," "immense."
- **Stated morals and tidy endings**: the narrator explains the takeaway, every thread resolves, the closing paragraph says what it all means. Humans leave some threads open and trust the reader.

### 5. Vocabulary (decays with each model release; flag clusters)

One hit from these lists is weak evidence. Flag a word when two or more from the lists appear in one paragraph, or when one word repeats across the piece.

- **2023-2025 era**: delve, tapestry, testament, boasts, bolstered, garner, vibrant, pivotal, crucial, underscore, meticulous, intricate/intricacies, interplay, foster, showcase, highlighting, emphasizing, enhance, align with, leverage (verb), robust, seamless, landscape, realm, nestled, renowned, groundbreaking, game-changer, cutting-edge, enduring, valuable, commitment to.
- **2026 era**: matters, quietly, genuinely, truly, deeply, fundamentally, steady, measured, deliberate, dependable, practical, meaningful, multifaceted, clearer, prioritize, universally, echoed, ultimately, furthermore, incredibly.
- **Intensifier adverbs and "real"**: "actually," "really," "honestly," "simply," "just," and "real/actual/genuine" before an abstract noun ("the real question," "genuine progress") when no fake version is in view.
- **Transitions**: "Additionally," "Moreover," "Looking ahead," "What comes next," "Together, these," "Another dimension."

### 6. Stock phrases

Whole phrases a model reaches for by default. A phrase is stronger evidence than a single word, but people use most of these too: one is worth a look, and three in a short piece is a pattern. The first two groups are the ones measured in 2026 models.

- **Importance, stated instead of shown**: "this matters," "why X matters," "matters most," "matters enormously," "what really matters," "just as important," "absolutely essential," "the deeper issue."
- **Softened contrast and range**: "rather than relying on," "rather than focusing on," "not necessarily," "not only about," "is more than a X," "Instead, it is," "adds another layer," "perhaps the most," "in practice," "makes it easier to," "can help you," "is especially helpful."
- **Evidence disclaimers**: "does not by itself establish," "should be treated as X rather than Y," "should be distinguished from," "based on available information."
- **Throat-clearing**: "when it comes to," "at the end of the day," "that being said," "it's worth noting," "it's important to note," "it goes without saying," "in an era where," "in a world where," "imagine a world where," "in this comprehensive guide."
- **False reveals**: "it turns out," "the real question is," "the real problem is," "the uncomfortable truth," "make no mistake," "this is where it gets interesting," "what surprised me most," "what struck me," "Speed isn't the problem. Trust is.", "Not because X. Because Y."
- **Summing up**: "the bottom line," "the key takeaway," "what's clear is," "that's the whole point," "remains to be seen," "only time will tell," "continues to evolve," "not without its challenges."
- **Worn figures**: "at its core," "the currency of," "the architecture of trust," "a double-edged sword," "strikes a balance," "sheds light on," "paves the way," "at the forefront of," "speaks volumes," "paints a clear picture," "the data tells a story," "the numbers speak for themselves," "a growing body of," "deep dive," "dive into," "unpack."
- **Clipped mastery slogans**: a short verb plus "the X" or "your X" standing in for a skill: "know the neck," "own the room," "master the craft," "trust the process," "find your flow," "speak the language." It sounds like expertise and never says what the person can do.
- **Launch and social copy**: "I'm thrilled to announce," "say hello to," "meet X, your new favorite," "it just works," "worth a look," "worth your time," "don't take my word for it," "curious to hear your thoughts," "I'd love your perspective," "feel free to reach out."

### 7. Punctuation, formatting and leftovers

- **Em-dashes (—)** for asides or emphasis. Rarer in GPT and Gemini output since 2026, still common in Claude output. Keep en-dashes in ranges, arrows (`→ ↔ ←`) and box-drawing.
- **Curly quotes** (`‘ ’ “ ”`) where the surrounding text uses straight ones. Weaker evidence now (Claude and Gemini rarely produce them; Chicago style and word processors do), but normalize them to the file's convention.
- **Over-structure**: headers on short pieces ("Overview," "Key Points," "Conclusion"), more than about three headers in 300 words, eight or more bullets in 200 words, title-case headings, a top heading that repeats the title, bold scattered through running prose, small tables that should be a sentence. Bold-lead-in lists (`- **Header:** text`) are a tell only when every block is one, and many house styles use them on purpose.
- **Emoji as decoration** (📝 🔥 ✅) in headings and bullets.
- **Chat leftovers**: "Certainly!", "Great question," "I hope this helps," "Let me know if," "Would you like me to," "Here's a revised version," knowledge-cutoff disclaimers ("as of my last update").
- **Placeholders and artifacts**: "[Your Name]," "INSERT_URL," "2025-XX-XX," `contentReference[oaicite:1]`, `utm_source=chatgpt.com` / `utm_source=openai` / `utm_source=copilot.com` in links, Markdown syntax in a medium that doesn't render it.
- **Fake-casual props**: "*checks notes*," "(yes, really)," "hot take:," "pro tip:," "fun fact:," one-word verdicts ("Wild.").
- **Service-voice reassurance** in emails and announcements: "X is here," "We read every message," "As always, just reply," "There's nothing to upgrade," "We're working on it," "Thanks for being with us." Keep the facts (it's free, reply to reach us) and drop the reassurance.
- **Closers that sell**: "Bookmark this," "This one is worth your time," "Don't sleep on this," and generic future closers ("may become one of the most important...").
- **Collaborative meta-narration**: "In this section we will explore," "let us examine." Direct teaching in second person ("you set the value," "we cover this next") is correct in a tutorial or guide; keep it.
- **History narrated in docs**: "This function was added to replace..." Docs describe the current state; history belongs in the changelog.

## Clean scans are only the first gate

Text from 2026 models often passes every scan below and still reads machine-made: the tells have moved into lead-ins, turns, sweeps and reassurances that grep can't separate from human writing. Before reporting a piece as already clean, list the sentences a skeptical reader would mark and decide each one in the report. For each sentence ask: does it state a fact, an instruction or a reason? A lead-in, turn, recap or reassurance that states none of these is a tell even when every scan is zero.

## Tell vs. legitimate (judge before you cut)

The most common mistake is flagging language that carries meaning. Read the sentence: if removing or swapping the word changes a concrete meaning, it was carrying weight.

- **Contrast**: the default fix is to state the positive claim. Keep a contrast only when its negative half corrects a belief the reader actually holds ("The flag is on by default, so you have to turn it off").
- **Hedges**: keep the hedge when it is the content (medical, legal, scientific uncertainty, "usually" that's true). Cutting those changes the claim.
- **"Actually"** marking a real correction stays. **"While"** meaning "at the same time" stays. **"Matters"** followed by a concrete consequence stays ("matters because retries can charge the customer twice").
- **Insider terms** stay when the audience is insiders, when the writer's own sample uses them, or when the word is literal ("the neck is warped" is about the neck).
- **Stock phrases with a literal job** stay: "in practice" set against a stated theory, "not necessarily" correcting a real inference, "it turns out" before a surprising result the writer found, "can help you" in a careful health claim.
- **"Leverage"** as a bargaining chip or "high-leverage" meaning high-impact: legitimate. **"Empower," "Craft," "Harvest"** as names of mechanics, tools or APIs: legitimate.
- **Real triads** that map to actual content (three roles, three pillars): keep.
- **Quoted material, code, examples of tells** (like this file's lists): out of scope. Code comments and error strings are cleaned separately and only when asked.
- **Informal registers** (chat, texts, casual posts): lowercase and fragments are the register there.
- **A writer's own sample wins.** If the user supplies their writing and it uses dashes or fragments at some rate, match that rate.

## Scan recipes

Set the target, then run. These print matches for judging. They avoid `grep -P`, which macOS grep lacks. Run in bash or zsh (scan 7 uses `$'...'` quoting). The recipes find candidates; read every hit before changing it.

```bash
TARGET=path/to/dir-or-file      # a dir, a file, or "."

# 1. Contrast framing (all forms)
grep -rniE "not (just|only|merely|simply)[^.]*\b(but|it'?s|it is)\b|is not simply|\bless (like|about|a) [^.]{1,40}(and|but) more (like|about)|rather than (merely|simply|just)|this (doesn'?t|does not) mean|isn'?t about [^.]{1,40}\. it'?s about|\bno [a-z]+, no [a-z]+, (and )?no\b" "$TARGET"

# 2. Staged run-ups, announced significance, closers
grep -rniE "here('?s| is) (the thing|why|what|how|the kicker)|let'?s break|the (catch|kicker|twist|truth is|best part)\b[?:]|^honestly\?|let me be clear|plot twist|matters because|distinction matters|matters more than|worth naming|the (interesting|tricky|hard) part|most people miss|nobody (tells|talks)|that'?s not nothing|sit with (that|this)|let that sink in|what (we|i) learned|(^|[.!?] +)whether you'?re|(beginners|experts|newcomers|novices|pros) alike|read that again|that'?s the (real|whole) (win|point)" "$TARGET"

# 3. Mannered prose and false agency
grep -rniE "load[- ]bearing|heavy lifting|earns? (its|their) keep|move[sd]? the needle|north star|solves this|light(s)? up|the picture changed|dial worth|under (its|their) own weight|\b(becomes|emerges|shifts) (a|the|real)\b|the (stakes|implications|reasons) (are|is) (high|significant|structural)|serves as|stands as|functions as|associated with|in connection with" "$TARGET"

# 4. Inflation, hedging, tradeoff denial
grep -rniE "testament|vital role|crucial role|setting the stage|turning point|indelible|rich (history|tradition|cultural)|without (sacrificing|losing|compromising|requiring)|could potentially|may (eventually|potentially)|not widely documented|experts (say|agree|argue)|studies (show|suggest)|every single|arguably the most|single most|in today'?s" "$TARGET"

# 5. Vocabulary, both eras (flag clusters; single hits are weak)
grep -rniE "\b(delve|tapestr|boasts|bolster|garner|vibrant|pivotal|crucial|underscor|meticulous|intricac|interplay|foster|showcas|enhanc|align with|leverag|robust|seamless|landscape|realm|nestled|renowned|groundbreaking|game[- ]chang|cutting[- ]edge|quietly|genuinely|deliberate|dependable|meaningful|multifaceted|universally|ultimately|furthermore|incredibly|profound|immense|moreover|additionally)" "$TARGET"

# 6. Chat leftovers, placeholders, tracking artifacts
grep -rniE "i hope this helps|let me know if|would you like me|^great question|great question[!.]|certainly!|we read every|as always,|just reply|thanks for (being|budgeting|using|choosing)|as of my (last|knowledge)|\[your [a-z ]+\]|insert_|20[0-9]{2}-xx-xx|oaicite|contentreference|utm_source=(chatgpt|openai|copilot)|checks notes|hot take:|pro tip:|fun fact:|bookmark this|don'?t sleep on" "$TARGET"

# 7. Punctuation: em-dashes in prose (excluding arrows/box-drawing), curly quotes, emoji
grep -rn -- "—" "$TARGET" | grep -v "→\|↔\|←" | grep -vE "─|━|│|┌|┐|└|┘|├|┤|┬|┴|┼"
grep -rnE "‘|’|“|”" "$TARGET"
LC_ALL=C grep -rnE $'\xF0\x9F|\xE2[\x98-\x9E]' "$TARGET" | grep -v "★\|→\|↔\|←"

# 8. Staccato runs: 3+ consecutive sentences of 5 words or fewer, per file
grep -rlE "[a-z]" "$TARGET" | while IFS= read -r f; do
  tr '\n' ' ' < "$f" | sed -E 's/([.!?]) +/\1\n/g' | awk -v f="$f" '
    { n = split($0, w, / +/); if (n > 0 && n <= 5) { run++; buf = buf " | " $0 } else { if (run >= 3) print f ":" buf; run = 0; buf = "" } }
    END { if (run >= 3) print f ":" buf }'
done

# 9. Same-opener runs: 3+ consecutive sentences starting with the same word
grep -rlE "[a-z]" "$TARGET" | while IFS= read -r f; do
  tr '\n' ' ' < "$f" | sed -E 's/([.!?]) +/\1\n/g' | awk -v f="$f" '
    { o = tolower($1); if (o == prev && o != "") { run++ } else { if (run >= 3) print f ": " run " sentences open with \"" prev "\""; run = 1 }; prev = o }
    END { if (run >= 3) print f ": " run " sentences open with \"" prev "\"" }'
done

# 10. Stock phrases (noisiest scan: look for several in one piece)
grep -rniE "\b(this|that) matters\b|\bwhy [^.?!]{1,40} matters\b|matters (most|enormously)|what (really|truly) matters|just as important|absolutely essential|the deeper (issue|question|problem)|rather than (relying|focusing)|not necessarily|not only about|is more than (a|an|just)\b|(^|[.!?] +)instead,? (it|this) (is|'s)|adds? another layer|perhaps the most|makes it easier|can help you|especially helpful" "$TARGET"
grep -rniE "does(n'?t| not)( by itself)? establish|should (not )?be (treated as|confused with|distinguished from)|based on available information|when it comes to|at the end of the day|that being said|worth noting|important to note|goes without saying|in an era (of|where|when)|(in|imagine) a world where|comprehensive guide|turns out|the real (question|problem|issue|story)|uncomfortable truth|make no mistake|(it|things) gets? interesting|what (surprised|struck) me|(isn'?t|is not) the (problem|issue|point)\.|(^|[.!?] +)not because" "$TARGET"
grep -rniE "bottom line|key takeaway|what'?s clear is|remains to be seen|only time will tell|continues? to evolve|not without its|at its core|the (currency|architecture|language) of|double-edged|str(ikes?|iking) a balance|sheds? light|pav(es?|ing) the way|at the forefront|speaks? volumes|paints? a [a-z]* ?picture|tells a story|speak for themselves|growing body of|deep dive|div(e|ing) in|let'?s unpack|thrilled to|say hello to|your new favorite|it just works|worth (a look|your time|exploring|checking out)|my word for it|to hear your thoughts|love your (perspective|thoughts|take)|free to reach out|absolutely right|be (upfront|fully transparent)|rather than bury" "$TARGET"
grep -rniE "\b(know(s|ing)?|own(s|ing)?|master(s|ing)?|trust(s|ing)?|speak(s|ing)?|feel(s|ing)?|find(s|ing)?|command(s|ing)?) (the|your) (whole |entire )?(neck|craft|room|game|basics|fundamentals|groove|flow|rhythm|language|process|terrain|instrument|stage|moment|voice)\b" "$TARGET"
```

Rhythm, stated morals, tidy endings and over-structure are for the structural read in step 4; judge them by eye, since a count won't settle them. Insider shorthand differs by field, so no recipe covers it: list the field's clipped terms (for guitar: neck, changes, chops, licks, pocket) and grep for those.

## Fix conventions

Preserve meaning, and never invent facts to make a sentence concrete. If the fix needs a specific the text doesn't have (a number, a name, a date), cut the vague sentence or flag the gap for the author.

- **Contrast framing** → state the positive claim. "It's less like a database and more like a log" → "It's an append-only log." Keep the contrast only under the carve-out above.
- **Staged run-up / colon reveal** → delete the hook and state the thing. "Here's the catch: it only runs on Linux." → "It only runs on Linux."
- **Announced significance** → delete the announcement and let the content carry it, or replace "matters because" with the concrete consequence.
- **Restating closer** → delete it. If the paragraph feels unfinished without it, the paragraph's last real sentence needs work.
- **Staccato run** → fold into one sentence that carries the facts. Keep a fragment only if it adds a new fact.
- **Same-opener run or matching skeletons** → combine two of the sentences, or reorder so the subjects differ.
- **Mannered metaphor** → the literal phrase. "Tests do the heavy lifting" → "Tests catch most regressions."
- **False agency** → name the actor and the action. "A fix emerged" → "Dana wrote a fix."
- **Vague declarative / vague association** → name the specific reason or relationship, or cut it.
- **Copula avoidance** → "is."
- **Stacked hedge** → one qualifier, or none if the claim is certain.
- **Vocabulary word** → the plain word that means it ("use," "key," "strong," "smooth," "important"), or delete the sentence if it carried nothing.
- **Stock phrase** → usually delete it and start at the next word ("When it comes to sleep, routine wins" → "Routine helps sleep"). If the phrase was the whole claim ("consistency matters most"), say what happens with and without the thing, or cut the sentence.
- **Borrowed insider shorthand** → the word the reader would use or search for. "Notes all over the neck" → "Notes all over the fretboard." If the insider term is worth teaching, define it once and then use it.
- **Clipped mastery slogan** → the ability it stands for. "Know the neck" → "Find any note on the fretboard without counting up from the open string." If the text doesn't say what the ability is, ask the author or use the plain name for the subject ("learn the notes on the fretboard").
- **Didactic disclaimer** ("it's worth noting") → delete the lead-in, keep the fact.
- **Manufactured triad** → keep the two that matter, or add real content for the third.
- **Chat leftover / placeholder / tracking parameter** → delete; strip `utm_source` from URLs.
- **Curly quotes** → the file's convention, usually straight `'` `"`.

### Dashes

Ask what the dash is doing. The best fix is usually a small rewrite; swapping punctuation is the fallback when a rewrite would change the meaning or rhythm.

- **Paired aside `— ... —`** → fold a short aside into the sentence; use parentheses if it is truly parenthetical; delete it if it carries nothing.
- **Dash joining two independent clauses** → usually two sentences, reordered if the second clause was the real point. Where the clauses are causally linked, say so ("because," "so"). Reserve the semicolon for short, tightly coupled clauses.
- **Dash before a summary or expansion** → colon.
- **Dash for a quick clause break** → comma, or drop the break.
- **Quota check**: if more than about a quarter of your dash fixes came out as semicolons, the pass was mechanical substitution. Restructure those sentences.

> Dash: `The cache is warm — the second call returns instantly.`
> Swap: `The cache is warm; the second call returns instantly.`
> Rewrite: `Because the cache is warm, the second call returns instantly.`

Mechanical patterns that map 1:1: `# Heading — Subtitle` → `:` (parens if the heading already has a colon); `**Bold lead** — explanation` → `**Bold lead:** explanation`; `**1 — Novice:**` → `**1 (Novice):**`.

**Bulk dash pass (many files):** a script biases toward 1:1 swaps, so use one only for the mechanical patterns above and hand-rewrite prose dashes, recording each rewrite as its own exact `old -> new` pair per file. Run specific pairs before globals like `("** — ", "**: ")`. Print a MISS for any pair that did not match, then re-grep to confirm zero. Watch capitalization when a clause break becomes a sentence break.

## Don't trade one tell for another

Cleanup has its own register, and it reads as machine-written too. One project's red-team found its rewrites scored zero on its own scanner while full of: clipped fragments ("Not the tool. The team."), staccato triplets, two- and three-word punch closers, symmetric antithesis, edgy aphorisms ("Open offices are where focus goes to die"), and forced folksy quirks. Never add contrarian takes, first-person asides, invented anecdotes or deliberate typos to make text feel human. Plain, specific sentences of varied length are the target.

## Verify before declaring done

- **Re-scan** with recipes 1-7 and 10. High-signal hits should be zero or individually justified.
- **Scan your own edits** with recipes 1, 2, 8 and 9. New staccato runs, punch closers or "Not X. Y." pairs in your rewrite mean the fix created a tell.
- **Fact check against the original.** Diff before and after and confirm every number, name, date, negation ("not," "never," "no"), conditional ("if," "unless") and meaningful hedge survived. Counting numbers alone misses dropped negations.
- **Semicolon count** before and after (`grep -c ";"`). A jump means dashes were laundered into semicolons.
- **Structured content**: if you touched JSON, links or code, re-validate them.
- **Read two or three passages aloud.** If a sentence sounds like marketing copy, a press release or a LinkedIn post, rewrite it.
- Confirm the domain terms and the teaching or author voice are intact.

## Report

State the outcome plainly: marker counts before and after by category, the changes made, and anything left on purpose with the reason (for example, "kept 3 hedges in the dosage section; they carry real uncertainty"). If the text was already clean, report that and stop. Make no edit just to show activity.

## Adapting to a project's conventions

Honor each project's house style when it has one:
- Check for a repo `CLAUDE.md`, a style guide, or an authoring skill that states the house voice, and defer to it. If a project has an authoring skill with its own voice rules, this skill is its auditing counterpart; keep the two consistent.
- Decide per project what counts as voice and what counts as a tell. Bold-lead-in lists, triads, dashes and second-person address all vary by house style.
- Prefer writing new text clean from the start over cleaning it afterward.
