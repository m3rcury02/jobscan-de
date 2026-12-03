"""Audit outreach drafts against CLAUDE.md, reading each draft from its dossier.

Usage: python3 outreach/audit_drafts.py [repo_root]. Exits 1 on any violation.
Add a slug to ALLOW when a new dossier quotes a digit that is not a metric (an ask, a role title)."""
import re, sys, glob, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
claude = (root / "CLAUDE.md").read_text()
gt = claude.split("## Candidate Ground Truth")[1].split("### Excluded")[0]  # proof-point section only
PH = "[HUMAN_OBSERVATION: add 1 specific finding from actually using their product/API/UI]"
BANNED = ["congrats", "congratulations", "love what you", "game-changing", "game changing", "synergy",
          "passionate", "passion", "rockstar", "rock star", "delve", "excited", "thrilled", "amazing",
          "revolutionary", "cutting-edge", "world-class", "ninja", "guru", "impressive", "huge fan",
          "leverage", "disrupt"]
# digits allowed without a CLAUDE.md source: the ask (15-minute, 2-week) and role titles quoted from JDs
ALLOW = {"fampay": {"2", "15"}, "sarvam-ai": {"15"}, "hevo-data": {"15"}, "optexity": {"2", "15"},
         "blue-machines-ai": {"15"}}
gt_nums = set(re.findall(r"\d[\d,\.]*", gt))
fail = 0
print(f"{'dossier':18} {'lines':>5} {'words':>5} {'w/o PH':>6}  checks")
for f in sorted(glob.glob(str(root / "outreach/*-dossier.md"))):
    slug = pathlib.Path(f).name.replace("-dossier.md", "")
    txt = pathlib.Path(f).read_text()
    m = re.search(r"## Outreach Draft\s*```\n(.*?)\n```", txt, re.S)
    problems = []
    if not m:
        print(slug, "NO DRAFT BLOCK"); fail += 1; continue
    lines = [l for l in m.group(1).split("\n") if l.strip()]
    draft = " ".join(lines)
    words = len(draft.split())
    wo = len(draft.replace(PH, "").split())
    if len(lines) != 4: problems.append(f"{len(lines)} lines, need 4")
    if not lines[0].startswith(PH): problems.append("line 1 does not start with HUMAN_OBSERVATION placeholder")
    if words >= 95: problems.append(f"{words} words >= 95")
    low = draft.lower()
    for b in BANNED:
        if re.search(r"\b" + re.escape(b) + r"\b", low): problems.append(f"banned: {b}")
    body = draft.replace(PH, "")
    for n in re.findall(r"\d[\d,\.]*", body):
        n = n.rstrip(".,")
        if n in ALLOW.get(slug, set()): continue
        if n not in gt_nums and n.replace(",", "") not in {g.replace(",", "") for g in gt_nums}:
            problems.append(f"number '{n}' not in CLAUDE.md proof points")
    # each draft must carry at least one metric from CLAUDE.md in lines 2-3
    l23 = " ".join(lines[1:3])
    if not any(n.rstrip(".,") in gt_nums for n in re.findall(r"\d[\d,\.]*", l23)):
        problems.append("lines 2-3 carry no CLAUDE.md metric")
    fail += bool(problems)
    print(f"{slug:18} {len(lines):>5} {words:>5} {wo:>6}  {'PASS' if not problems else 'FAIL: ' + '; '.join(problems)}")
sys.exit(1 if fail else 0)
