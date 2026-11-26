# CloseoutSeal

**Local-first construction project closeout, as-built drawings, warranties, O&M manuals, training records, and final handover evidence sealer for field operators and GCs.**

Offline. Deterministic. Pay once. Compatible with QuantumGuard CONTRACT-v1 and the Operator Pages suite.

**We don’t promise anything we prove it.**

## Why CloseoutSeal?

Projects stall at closeout. Owners delay final payment. Warranty callbacks explode. As-builts don’t match the field. O&M manuals arrive incomplete. Someone later claims “that system was never commissioned” or “we never received the warranties.”

CloseoutSeal captures structured closeout packages (as-built markups + hashes, warranty certificates, O&M, training sign-offs, final punch closure, commissioning results, lien waivers, substantial completion docs) and seals them into a client-verifiable QuantumGuard evidence bundle.

- No SaaS. No subscription. Runs completely offline after key setup.
- Clients, owners, facility managers, or auditors verify with free QuantumGuard verifier (`qg verify`).
- Deterministic: same inputs → same sealed pack. Same inputs always produce the same pack.
- Pairs with SubmittalSeal, ChangeOrderSeal, PunchListSeal, SafetySeal, QualitySeal, LienWaiverSeal, and the rest of the Operator Pages suite.

## Quick Start

```bash
pip install cryptography

python3 src/closeoutseal.py --demo
python3 src/closeoutseal.py --json samples/closeout-001.json --out sealed-closeout.json
```

Verify:
```bash
qg verify sealed-closeout.json
```
Expected: **PASS**.

## What you can sell

| SKU       | Price   | Includes |
|-----------|---------|----------|
| Operator  | $99     | CLI + sample templates + key setup guide + 1-year email support |
| Command   | $249    | + batch mode + CSV/HTML export + multi-package indexing + reseller rights |
| Agency    | $599    | + white-label + multi-site key management + closeout checklist generator |

**Contact:** danpennic@gmail.com for production checkout links.  
Repo: https://github.com/danpennic-sys/closeoutseal

Source free under Apache-2.0 OR MIT. Commercial packs sold separately.

## License

Apache-2.0 OR MIT
