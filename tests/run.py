#!/usr/bin/env python3
"""Tests for SKILL.md. Checks that it catches tells and that it leaves good writing alone.

  python3 tests/run.py                   scan tests (seconds, no model)
  python3 tests/run.py --judge           also run the skill on each judge case through `claude -p`
  python3 tests/run.py --judge --runs 3  repeat each judge case, since answers vary

Scan tests read the grep recipes out of SKILL.md, so they test what the skill really runs.
"""
import argparse, difflib, glob, json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = (HERE.parent / "SKILL.md").read_text()
# Hits per 1,000 words allowed on human writing (the Perl FAQ, which predates language models).
BUDGET = {"1": 0.1, "2": 0.15, "3": 0.25, "4": 0.1, "5": 0.4, "6": 0.1, "10": 0.4}
# Share of the words in a flagged human paragraph that must come back unchanged.
MIN_SAME = 0.85

def recipes():
    """{recipe number: [pattern, ...]} for the case-insensitive phrase scans."""
    out, num = {}, None
    for line in SKILL.splitlines():
        if m := re.match(r"# (\d+)\. ", line):
            num = m[1]
        elif m := re.match(r'grep -rniE "(.*)" "\$TARGET"$', line):
            out.setdefault(num, []).append(m[1])
    return out

def grep(pattern, text):
    r = subprocess.run(["grep", "-niE", pattern], input=text, text=True, capture_output=True)
    if r.returncode > 1:
        sys.exit(f"grep rejected a pattern: {r.stderr}")
    return {int(l.split(":", 1)[0]) - 1 for l in r.stdout.splitlines()}

def human_text():
    pods = sorted(glob.glob("/System/Library/Perl/5*/pods/perlfaq[1-9].pod"))
    return "\n".join(Path(p).read_text(errors="ignore") for p in pods)

def human_cases():
    """Human paragraphs that a phrase scan flags: where an over-eager edit is most likely."""
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", human_text()) if p[:1] not in " =\t"]
    paras = [p for p in paras if 35 <= len(p.split()) <= 160]
    hit = set().union(*(grep(p, "\n".join(paras) + "\n") for ps in recipes().values() for p in ps)) if paras else []
    return [{"name": " ".join(paras[i].split()[:6]), "kind": "human", "text": paras[i]} for i in sorted(hit)]

def scan_tests():
    fails, rec = 0, recipes()
    if set(rec) != set(BUDGET):
        sys.exit(f"SKILL.md has scans {sorted(rec)}, this test expects {sorted(BUDGET)}")
    cases = [l.split("\t") for l in (HERE / "scan_cases.txt").read_text().splitlines() if l and l[0] != "#"]
    text = "\n".join(c[1] for c in cases) + "\n"
    hits = {}
    for n, pats in rec.items():
        for p in pats:
            for i in grep(p, text):
                hits.setdefault(i, set()).add(n)
    for i, (want, line) in enumerate(cases):
        if (i in hits) != (want == "HIT"):
            fails += 1
            print(f"FAIL scan: wanted {want}, scans that hit: {sorted(hits.get(i, [])) or 'none'}: {line}")
    print(f"scan cases: {len(cases) - fails}/{len(cases)} right")

    human = human_text()
    if not human:
        print("SKIPPED human-writing check: no Perl FAQ on this machine")
        return fails
    words = len(human.split())
    lines = human.splitlines()
    for n, pats in rec.items():
        found = set().union(*(grep(p, human + "\n") for p in pats))
        rate = 1000 * len(found) / words
        over = rate > BUDGET[n]
        fails += over
        print(f"{'FAIL' if over else 'ok  '} scan {n} on {words:,} human words: {len(found)} hits, "
              f"{rate:.2f} per 1,000 (limit {BUDGET[n]})")
        if over:
            for i in sorted(found)[:15]:
                print("      ", lines[i].strip()[:110])
    return fails

PROMPT = """Apply the skill to the text below. You have no tools, so do the scans by reading.
Return only the final text, inside <out></out>. If nothing needs changing, return it exactly as given.

<text>
{}
</text>"""

def norm(s):
    return " ".join(s.replace("’", "'").split())

def judge(case, model):
    with tempfile.TemporaryDirectory() as d:  # an empty folder, so no project instructions load
        r = subprocess.run(["claude", "-p", "--model", model, "--setting-sources", "", "--strict-mcp-config",
                            "--tools", "", "--no-session-persistence", "--system-prompt", SKILL],
                           input=PROMPT.format(case["text"]), text=True, capture_output=True, cwd=d, timeout=180)
    m = re.search(r"<out>(.*?)</out>", r.stdout, re.S)
    if not m:
        return "no answer", (r.stdout + r.stderr)[:300]
    out = norm(m[1])
    if case["kind"] == "keep":
        return ("" if out == norm(case["text"]) else "changed text that should stay"), out
    if case["kind"] == "human":
        same = difflib.SequenceMatcher(None, norm(case["text"]).split(), out.split(), autojunk=False).ratio()
        return ("" if same >= MIN_SAME else f"only {same:.0%} of the words kept"), f"[{same:.0%} same] {out}"
    bad = [f"still has '{g}'" for g in case["gone"] if g.lower() in out.lower()]
    bad += [f"lost '{k}'" for k in case["kept"] if k.lower() not in out.lower()]
    return "; ".join(bad), out

def judge_tests(model, runs):
    cases = json.loads((HERE / "judge_cases.json").read_text()) + human_cases()
    jobs = [c for c in cases for _ in range(runs)]
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(lambda c: judge(c, model), jobs))
    fails = 0
    for i, c in enumerate(cases):
        mine = res[i * runs:(i + 1) * runs]
        bad = [r for r in mine if r[0]]
        fails += bool(bad)
        print(f"{'FAIL' if bad else 'ok  '} {c['kind']} {c['name']}: {runs - len(bad)}/{runs}")
        if c["kind"] == "human":
            print("       words kept:", ", ".join(o[1:5].strip(" s") for _, o in mine))
        for why, out in bad:
            print(f"       {why}\n       -> {out}")
    return fails

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--judge", action="store_true")
    a.add_argument("--runs", type=int, default=1)
    a.add_argument("--model", default="claude-opus-5-6")
    a = a.parse_args()
    fails = scan_tests()
    if a.judge:
        fails += judge_tests(a.model, a.runs)
    print("PASS" if not fails else f"{fails} FAILED")
    sys.exit(bool(fails))
