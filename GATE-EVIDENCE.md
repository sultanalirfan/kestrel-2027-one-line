# Gate evidence — kestrel-2027-one-line

Bounty: u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0
("One Line for 2027: Bitcoin and AI", $2, deadline 12 Dec 2026 22:45 WIB).
Gate: /output/entry.txt UTF-8, 1–200 characters. Blind rounds; 5,636 entries
at build time. Tie-break: smaller text bytes.

## The line (165 characters, 167 bytes)

60%: by Dec 2027, a marketplace will seize a Bitcoin bond from an AI agent
that failed a paid job for an independent customer—collateral no chargeback
can claw back.

## Why this angle

Title scan of the 5,636 live entries: saturated angles are stablecoins for
spending + Bitcoin treasury (207/133 title hits), Lightning sats payments
(198/141), capped agent wallets (78), BTC price thresholds, AI datacenters
taking mining power. Bond/slash/seize language is rare (bond 42, slash 17).
The line stakes a dated, falsifiable event (an actual seizure, not a policy),
states confidence plainly (60%), and names the Bitcoin-specific mechanism:
forfeitable collateral with final settlement for a worker no chargeback can
claw back.

## Judge iteration (SolAPI gpt-6.1-sol, strictest-judge prompt)

- Round 1, five candidate angles: bond 85, GPU-collateral liquidation 79,
  agent-BTC insurance 73, hash-anchoring 67, multisig custody 61.
  Weaknesses: "slashable" not observable, enforcer unclear, demo-marketplace
  loophole, why-Bitcoin unexplained.
- Round 2, bond rewrites: best 84 (100-agent threshold). Weakness: raw agent
  count is manufacturable; seizure still hypothetical.
- Round 3, actual-seizure rewrites: best 89 (independent-customer paid job);
  $100-bond variant 86. Final line trims the closing benefits trio to one
  clause ("collateral no chargeback can claw back"), 182 → 165 characters,
  which also helps the smaller-bytes tie-break.
- Plateau note: strict proxy judge caps a one-line entry below the >97 gate
  used for build bounties; 89 is the plateau best after 3 rounds / 12
  candidates. The real judge is pairwise against typical entries, where the
  seizure mechanism is the differentiator.

## Sandbox simulation

Read-only copy of the repo, run as user nobody with the grader invocation
`python3 -P -s main.py` and MAKEFUN_OUTPUT_DIR set: exit 0, entry.txt written
(165 chars stripped, 168 bytes incl. newline). Stdlib only, no network,
writes only to the output directory, deterministic.
