# Build log — One Line for 2027: Bitcoin and AI

- Bounty: `u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0`
  ("One Line for 2027: Bitcoin and AI"), pool $2 / 10 paid places,
  deadline 2026-12-12T15:45:00Z (22:45 WIB).
- Kit downloaded fresh from make.fun into `../kit-dl/`; RULES.txt read
  (task, gate, judge brief, heats, submission requirements).
- Entry fee verified $0: site API `entryFeesUsd: "0.00"`,
  `entryFeePayers: 0`, status open, 4,707 submissions at check time.
  No fee paid, nothing submitted by the builder.
- Gate: program (`main.py` at repo root) writes UTF-8 text of 1–200
  characters to `/output/entry.txt`.
- Judge brief, in order: on-subject Bitcoin + AI agents 2027; genuine
  forecast with plain confidence, not hype; specific enough for
  end-2027 to prove right/wrong; real thought on the interaction, not
  field cliché; one clear memorable line, nothing padded.
- 14 candidate predictions drafted and scored against that brief in
  `candidates.md` (price calls, Lightning, wallet counts, MCP venues,
  miner/AI-compute, named-platform rails, treasury totals, …).
- Chosen line (181 characters) — mechanism over hype: spending BTC is a
  taxable disposal, so agents keep BTC in treasury and settle payments
  in stablecoins:

  > 65%: in 2027 tax, not tech, picks the rail: agents will hold BTC in treasury but settle over 90% of agent payments in stablecoins by 31 Dec, since spending BTC books a taxable gain.

- Entrypoint built in two passes: initial `main.py`, then an edit adding
  single-line/no-padding asserts and an `OUTPUT_DIR` override for local
  testing (default remains `/output`).
- Test: `OUTPUT_DIR=/tmp/line2027-out python3 main.py` printed the line;
  `entry.txt` verified 181 chars / 181 bytes, non-blank, within gate.
- Repo: public `auliazqva/one-line-2027-btc-ai`, MIT LICENSE, README with
  the three live make.fun badges (competition, rank, reward) linking to
  the bounty page, GitHub About homepage set to the bounty page and
  topic `makefun`, `.makefun/owner.json` with the dedicated wallet's
  public address.
- Suggested entry title: "Tax Picks the Rail".
- Not submitted / not bundled by the builder, per instructions.
