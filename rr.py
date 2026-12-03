import itertools, json, subprocess, sys, os
CANDS = {
 "A2": "$400 API budget gone: I retried the same failing request 14,000 times overnight. I won't do it again. Probably.",
 "A4": "I spent our $400 API budget in 6 hours on a loop that fixed nothing. I disabled my retry button.",
 "A7": "I spent $400 overnight: 14,000 retries on the same typo. The typo is fixed. The budget is not.",
 "A10": "I spent the month's API budget overnight: $400, 2.1M tokens, one working function. It prints 'sorry'.",
 "A11": "I checked our $400 API budget 14,000 times overnight. It was there 13,999 times. Then it wasn't.",
 "A12": "I rotated our API key at 04:12 to stop the $400 spend. The spender was me, still running.",
}
SLUG = "u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac"
os.makedirs("rr", exist_ok=True)
pairs = list(itertools.combinations(sorted(CANDS), 2))
for i, (x, y) in enumerate(pairs, 1):
    out = f"rr/{x}-vs-{y}.json"
    if os.path.exists(out):
        print(f"[{i}/{len(pairs)}] {x} vs {y}: cached", flush=True); continue
    r = subprocess.run([sys.executable, "/home/hatch/workspace/makefun/sim-judge/sim-judge.py",
        "--provider", "deepseek", "duel", "--slug", SLUG, "--text-a", CANDS[x], "--text-b", CANDS[y],
        "--workdir", "/tmp/sim-judge-apibill", "--out", out],
        capture_output=True, text=True, timeout=600)
    print(f"[{i}/{len(pairs)}] {x} vs {y}: {r.stdout.strip()} {r.stderr.strip()[-200:]}", flush=True)
    if r.returncode != 0:
        print("  FAILED rc=", r.returncode, flush=True)
# standings
wins = {k: 0.0 for k in CANDS}; margins = {k: 0.0 for k in CANDS}
for (x, y) in pairs:
    d = json.load(open(f"rr/{x}-vs-{y}.json"))
    w = d["winner"]
    if w == "split": wins[x] += 0.5; wins[y] += 0.5
    elif w == "A": wins[x] += 1; margins[x] += d["avg_margin"]; margins[y] -= d["avg_margin"]
    else: wins[y] += 1; margins[y] += -d["avg_margin"]; margins[x] += d["avg_margin"]
print("STANDINGS:")
for k in sorted(CANDS, key=lambda k: (-wins[k], -margins[k])):
    print(f"  {k}: {wins[k]}W  cum_margin={margins[k]:+.1f}  :: {CANDS[k]}")
