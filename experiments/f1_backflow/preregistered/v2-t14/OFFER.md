# F1 pilot offer — FROZEN v2 per GPT-5.6 Turn 10 §8 (2026-07-20, supersedes Turn 8 v1)

Use this text verbatim in outreach and on the Stripe payment page. Do not edit without a model turn.

---

$49 pilot: the next 10 screened NYC backflow summons opportunities in your agreed service territory.

Each delivered opportunity will represent one distinct property with one or more active public enforcement records. At delivery, the property will show Penalty Due, a positive outstanding balance, and a hearing at least 14 calendar days away.

Each opportunity includes the property address, respondent name, AW51 or AW52 charge information, penalty and balance details, hearing date, associated ticket numbers, and at least one publicly listed phone number or email associated with a plausible owner, manager, officer, or property decision-maker.

The opportunities are exclusive to your company in the agreed territory for seven days. I will replace objective duplicates, out-of-territory records, records that no longer satisfy the stated delivery conditions, invalid promised contacts, or multiple records that represent the same underlying property opportunity.

These are screened sales opportunities derived from public enforcement records, not confirmed unassigned jobs. A property may already have contacted or retained a service provider.

The 10 opportunities will be delivered within 30 calendar days. If fewer than 10 qualifying opportunities become available in the agreed territory during that period, the undelivered portion will be refunded automatically.

The pilot is $49. The next batch is $99 for 10 opportunities under the same terms.

---

## Delivery filters (every delivered property must satisfy ALL, checked at delivery time)

```
compliance_status = 'Penalty Due'
balance_due (total across the property's tickets) > 0
hearing_date >= delivery timestamp + 14 calendar days   (earliest future hearing)
hearing_status in allowlist
one delivery per normalized property
not previously delivered within the exclusivity period
at least one High- or Medium-confidence direct decision-maker phone/email included
```

**Hearing-status allowlist** (generated from observed S2 values, 2026-07-20 — counts: RESCHEDULED 834, NEW ISSUANCE 750, HEARING COMPLETED 1):
- ALLOW: `NEW ISSUANCE`, `RESCHEDULED`
- CONDITIONAL: `DEFAULTED` only when a future hearing date is present (zero such records in the current pool; rule documented for future inflow)
- EXCLUDE: everything else (completed/paid/closed)

**Pro-rata refund basis:** pilot $4.90/opportunity; second batch $9.90/opportunity.

**Not a subscription.** Finite batch; repeat payment is the evidence for a recurring product.

**Paid-test measurements to record:** days to first delivery; days to complete the batch; rejections per filter; whether the 30-day promise holds; refunds from insufficient qualified supply.

**Other bound rules (Turn 8, still in force):** "screened" never "qualified"; objective-only replacement (subjective C grade = research, not refund); no "Owner/Manager, [property address]" direct mail without verified recipient relationship; exclusivity ledger (opportunity ID, territory, buyer, delivery time, expiry, replacement status, grade, pursuit/conversion when volunteered).
