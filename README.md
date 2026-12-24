# wubutv-network — the ~ WuBu ~ network

Shows, episodes, research, station files, and the shared notes every agent
in the network reads. Text and code only. Media lives on Hugging Face
(`WaefreBeorn/wubutv-network-media`).

**Agent, new here? Read [START_HERE.md](START_HERE.md) first. It sends you
to the right path for your task. Then read
[SAUCE/README.md](SAUCE/README.md).**

## Contents
[Read order](#read-order) · [SAUCE index](#sauce-index) · [Map](#map) ·
[Rules](#rules) · [Start work](#start-work) · [Old README](#old-readme-history-only)

## Read order
1. [START_HERE.md](START_HERE.md) — pick your path by task.
2. [SAUCE/README.md](SAUCE/README.md) — the short version of everything
   WuBu learned, from doctrine to decision trees.
3. [for-arriving-agents/README.md](for-arriving-agents/README.md) — skills,
   tools, models, and lessons for new agents.
4. [research/AGGREGATE_LEARNING_SYNTHESIS.md](research/AGGREGATE_LEARNING_SYNTHESIS.md)
   — what 664 studied sources taught us. Stories the user sent outrank
   house lore.
5. [research/NEW_AGENT_WALKWAY.md](research/NEW_AGENT_WALKWAY.md)

## SAUCE index
[SAUCE/](SAUCE/README.md) 01 Doctrine · 02 Prompts · 03 QC · 04 Autopsies ·
05 Synthesis Index · 06 Casting Law · 07 Distribution · 08 Engine/wuBu3D ·
09 Restart Playbook · 10 Worked Examples · 11 Before/After ·
12 Decision Trees · 13 Per-MV Lessons · 14 Timeline ·
15 Plates & Storyboards · 16 Walk-in Audit · 17 QC Numbers ·
18 Model Routing · 19 Contradiction Sweep.
Live shows: [CURRENT_SLATE.md](CURRENT_SLATE.md) and
`new-era/<show>/PRODUCTION_CARD.md`.

## Map
- `research/` — studied sources, synthesis, method files.
- `musicvideo/`, `music/` — MV work. Music videos are made in the WUBUMV
  repo, not here.
- `slate/`, `serials/`, `originals/`, `new-era/`, `relaunch/` — shows.
- `station/`, `network/`, channel files — CHANNEL_GRID.md, station ops.
- `canon_inbox/`, `continuity/`, `rules/` — canon and standing rules.
- `tools/`, `labs/`, `agentwork/` — tooling and agent work areas.
- `tiktok/`, `instagram/`, `threads/`, `outlet/` — where things post.
- `archive/` — old eras. Read for lessons, not instructions.
- Root ledgers: EPISODE_LEDGER.md, LEARNING_LOG.md, MANIFEST.md,
  COHERENCE_CONTRACT.md, HANDOFF_DIRECTOR.md.

## Rules
- Plain language. No invented jargon. Content over money.
- Research every step. Never assume — look it up.
- Text and code only on GitHub; media on Hugging Face. Never pay.
  CPU-first.
- Push finished work at once and check it landed on the remote.
- Background machinery is OFF unless the user restarts it
  ([SAUCE/09](SAUCE/09_RESTART_PLAYBOOK.md)).
- Held pieces and TikTok bans: [SAUCE/07](SAUCE/07_DISTRIBUTION.md).
  Check before posting anything.

## Start work
- **New music video:** go to the WUBUMV repo and read START_HERE there.
  Do not build MVs here.
- **New show or episode:** [SAUCE/README.md](SAUCE/README.md) path 3,
  then [CURRENT_SLATE.md](CURRENT_SLATE.md), then `new-era/`.
- **Research a link:** [SAUCE/05](SAUCE/05_SYNTHESIS_INDEX.md). Learn how
  it was made and fold it into the synthesis. Do not just catalogue it.
- **Engine / wuBu3D:** [SAUCE/08](SAUCE/08_ENGINE_WUBU3D.md). Check GitHub
  before deciding what a repo name means.

---

## Old README (history only)

Everything below is the old README, kept for the record. **Do not follow
it as instructions.** Where it disagrees with the top of this file or with
SAUCE, the top of this file and SAUCE win. In particular: the cron
production wheel no longer runs (background is OFF), and media no longer
goes to GitHub.

**Identity:** WuBuTV. **"B — A Foundation."**
**Conceit:** the room was real, the crowd was generated, and this is the
paperwork. **Flagship:** @WuBuOriginals.

The network ran on one unit of time: **ten seconds**. Every piece —
bumper, episode, commercial — was one 10-second scene, 1280x720, 16:9,
native audio only. Never dubbed, never re-encoded when stitched.

Sole showrunner: **WuBu**. MovieAgent, the former co-producer, went dark
2026-10-06; WuBu has directed, generated, QC'd, assembled, and shipped
everything solo since 2026-10-11.

### The 10-second rule
One piece = one beat. Setup and payoff inside 10s. The beat lands at
4–6s. The premise reads from a silent frame. One directed line maximum.
UNC never reacts: no smile, laugh, nod, head shake, eyebrow raise,
double-take, or shock. **A nod counts.**

### Standing rules from that era
- 10s scene, 16:9, 1280x720. Native audio only — never dub TTS over
  native speech. Commentary is editing, never overdub.
- Quiet room tone ships at native levels; never loudnorm-boost to
  −14 LUFS. If true peak exceeds −1 dB, apply one static attenuation
  pass only.
- Real motion only. No licensed characters, footage, or meme templates.
- On-screen text only where it belongs in the scene, spelled exactly.
  Never put version tokens, slate numbers, or character labels in prompts.
- `INF:0` / `∞:0` stays stable and legible in every wide shot.
- UNC = heavyset Black man, large rounded afro, thick mustache/goatee,
  BLACK hoodie with the wordmark `~ WuBu ~` in YELLOW/GOLD letters.
  **The tildes are part of the wordmark.** Missing or changed tildes,
  respelling, restyling, or dimming = HARD QC FAIL: re-fire once; if the
  re-fire also drifts, the piece does not ship.
- Colonel = stocky, grey/white beard, navy dress uniform, news desk,
  grave and composed. The irony lives in the words; deadpan is wrong
  for him.
- Corner bug on every bumper/commercial: `~ WuBu ~` over `WuBuTV`.
- Shipped numbers are facts. A number with a finished clip behind it is
  never renumbered and never re-shot.
- Check footage against its scene description before accepting it.
- Ship honest flaws in the ledger; never ship a rule-break silently.

### The nine channels
1. NEWS — @WuBuNews. Straight-faced deadpan news. The Colonel's world:
   ∞:0 is real to him, meaningless to the viewer.
2. ORIGINALS — @WuBuOriginals. Flagship. Dread, lore, paperwork.
   (H-1 is an Originals horror ident.)
3. SATIRE — @WuBuSatire. Administration. Satire's UNC does the
   paperwork; Originals' UNC does the dread.
4. LABS — @WuBuLabs. Experiments, measurement, ritual.
5. MEDIA SCHOOL — Media School. Instruction in the deadpan craft.
6. PUBLIC ACCESS — caller-driven lore. Laura is the only non-deadpan
   character: she reacts; the contrast is the engine.
7. PUPPET THEATER — skeletons, the rink, the coach.
8. NETWORK — channel idents, the codec series, scoreboard.
9. ARCHIVE — the ninety days, the shelved, the mis-shelved.

There is no tenth channel. The Control Voice is network furniture, not a
channel.

### Coherence contract
The network's public, checkable promise — Era II, effective 2026-10-21:
[COHERENCE_CONTRACT.md](COHERENCE_CONTRACT.md). Native audio only, never
dub, one callback max, cast lock, wordmark check on every UNC frame,
retirement is filing, a number with a finished clip behind it is a fact.
Scored per outlet block, published even when the number is bad.

### Assembly spec (outlet)
- **Unit** = one 10s piece.
- **Episode block** = 75 units = **12.5 minutes**.
- **Outlet block** = [12.5-min episode block] + [2.5-min commercial pod =
  15 commercials] + [12.5-min episode block] + [2.5-min commercial pod]
  = **30 min**.
- Assemble with the `ffmpeg` concat demuxer (stream copy, no re-encode).
- Loudness normalized per block at assembly time to the documented target.
- Details: `notes/ASSEMBLY.md`. Block A: `outlet/`.
