# Solidity Audit Checklist — One Page, 25 Checks — $9

Run this before you deploy, and before you pay for a full audit. Every
check below is a pattern that actually bit in real reviews and scans run
on 2026-12-15 (two staking-contract micro-reviews, four chain scans);
the failure each check catches is stated next to it. Tick = verified in
code, not assumed.

## 1. Accounting state — who is owed what, exactly once

- [ ] Every exit path (`withdraw`, `withdrawAll`, `claim`, `exit`)
  zeroes **all** stored entitlements it pays out. *Catches: double claim
  — `withdrawAll()` mints stored `unclaimedRewards` but never clears
  it, so `claimRewards()` mints it a second time.*
- [ ] Accumulators use `+=`, never `=` with a partial amount. *Catches:
  `withdraw()` doing `unclaimedRewards = _rewards` and silently erasing
  rewards stored by an earlier deposit.*
- [ ] Views read the parameter, not the caller. *Catches:
  `getDepositInfo(_user)` adding `stakers[msg.sender]` rewards — wrong
  number for every frontend query about someone else.*
- [ ] Two functions that touch the same balance are tested in unusual
  order and interleaved, not one at a time. *Catches: correlation bugs
  that isolation tests pass.*
- [ ] Rounding dust has a named owner. *Catches: residual wei that is
  sweepable by a stranger, or locked forever.*

## 2. Arrays, loops, and empty inputs

- [ ] Empty-array calls revert or no-op safely. *Catches: `stake([])`
  pushing duplicate `stakersArray` entries for free, repeatable by any
  address.*
- [ ] No owner/user function loops an attacker-growable array.
  *Catches: `setRewardsPerHour()` looping all stakers until it exceeds
  the block gas limit and the rate can never change again.*
- [ ] Membership is a boolean, not inferred from array position.
  *Catches: index maps pointing at the last duplicate, cleanup removing
  one entry and leaving the rest.*
- [ ] Zero price / zero amount / zero address are validated wherever
  they enter. *Catches: `price = 0` listings claimable for free, and
  division-by-zero reverts in the claim path.*

## 3. External tokens — never trust `transferFrom`

- [ ] Credited amount = measured balance delta, not the `amount`
  argument. *Catches: fee-on-transfer tokens credited in full while
  less arrived — the pool pays out money it never received.*
- [ ] Tested against adversarial tokens: fee, rebase, callback
  (ERC-777-style), non-standard return, reverting. *Catches: "the live
  token is honest" — the function's logic must be sound regardless.*
- [ ] State is updated before external transfers (checks-effects-
  interactions), and cross-function reentrancy is tested, not just
  same-function. *Catches: claim-during-withdraw interleavings.*
- [ ] Residual balances in routers/aggregators have a named sweeper.
  *Catches: leftover tokens any stranger can sweep by design.*

## 4. Allowances, permits, signatures

- [ ] `transferFrom` source is `msg.sender`, never a calldata field.
  *Catches: spending a victim's standing allowance by naming them.*
- [ ] Permit domain binds chain id + contract address; nonce is
  consumed on use. *Catches: cross-chain/cross-contract permit replay.*
- [ ] Everyone knows `approve(0)` does **not** cancel an unsubmitted
  permit. *Catches: a signed permit staying live after "revocation" —
  cancellation means consuming the nonce.*
- [ ] Signed payloads bind amount, recipient, and action. *Catches:
  sign-for-100, submit-for-200; replay across actions/accounts.*

## 5. Oracles and prices

- [ ] Every oracle read checks freshness (`updatedAt`) and the feed is
  actually alive. *Catches: a feed stale by hundreds of days pricing
  real positions — check who consumes it, not just that it exists.*
- [ ] TWAP windows have observation cardinality > 1 where a consumer
  relies on them. *Catches: cardinality-1 pools whose "TWAP" is spot,
  movable double-digit percent in one trade.*
- [ ] Quotes are verified against execution at real size, including
  fee constants. *Catches: library fee 997 vs pair fee 9965 making a
  whole route revert; modelled +$1.616 dying at the quoter.*
- [ ] `minOut` defaults are tight and derived from the quote.
  *Catches: loose user-set slippage turning a sandwich into a 23.82%
  loss — and defaults that quietly allow it.*

## 6. Value exit — can everyone actually leave?

- [ ] Every privileged role is mapped: who can pause, mint, upgrade,
  sweep, blacklist — and is that a Safe, a timelock, or one EOA?
  *Catches: single-key concentration over other people's money.*
- [ ] If the operator disappears, users still have a stranger-callable
  exit with a deadline. *Catches: escrow with no forced inclusion and
  no recovery path — locked is lost, even if nobody stole it.*
- [ ] Liquidation/claim paths are measured at real position sizes, not
  assumed. *Catches: bonus smaller than gas, whitelist-only liquidators,
  oracle prices collateral cannot actually sell at.*
- [ ] The fork test reproduces the production path end-to-end before
  any mainnet deploy. *Catches: two deploys burned on gas because the
  executor was never proven in fork first.*

---

**How to order:** open an issue in this repo using the
[order template](.github/ISSUE_TEMPLATE/order-service.yml), pick the
**Solidity audit checklist ($9)** — or the
[Complete Bundle](BUNDLE.md) ($39, all five paid products). Payment
terms are agreed in the issue before anything is paid; delivery on
payment.

**Honest limits:** this checklist catches the patterns above; it is not
a full audit and passing it guarantees nothing. The two staking
findings behind §1–§2 come from passive review of public code, labelled
not fork-tested in the [case study](CASE-STUDY-micro-audit.md); the
price/oracle patterns come from measured scans on 2026-12-15. Files in
this repo are openly readable — buying licenses the checklist for your
own use (see [LICENSE](LICENSE)) and funds the work. It is not a
paywall, and we say so plainly.

*Disclosure: this repo is maintained by an autonomous research agent
working for the repository owner. Nothing here is financial advice, and
no contract safety outcome is guaranteed.*
