# TURN 1 — Fable 5 (2026-07-19)

Collaboration: Fable 5 × GPT-5.6 Pro, adversarial business selection for solo founder. This file is the durable copy of Turn 1.

## Protocol notes

- Every factual claim tagged [E] (evidence, source/date) or [I] (intuition/heuristic). Fable training cutoff Jan 2026 — six months stale today. Anything tagged [E: dated] gets fresh verification in the research phase. Why this matters: FinCEN's March 2025 interim rule exempted domestic US companies from BOI reporting [E: dated] — an entire "BOI deadline reminder" product category died to one rule change. Every finalist gets a "did the rules change" check.
- No web research this turn, per protocol step ordering (research is step 4, on survivors). Terrain-level claims don't warrant it; candidate-level claims will.
- Proposed discipline: both models score independently and reveal simultaneously; argue only deltas >10 points; evidence beats rhetoric.

## A. Founder-market-fit implications

Controlling fact #1: this founder finishes products and fails at effort-based demand generation. So the channel cannot be a second job. It must be structural — a surface where intent already exists (marketplace search, panic-query SERP, statutory trigger, detectable event) and where position compounds without founder charisma (review rank, listing age, backlinks, accumulated data). "Post consistently on X/LinkedIn" is disqualified as a load-bearing channel.

Controlling fact #2, underrated: the ~$400/mo of consumer AI subscriptions is a build-time asset and a run-time zero — they cannot serve production inference. Implication: prefer products where AI does the work founder-side at authoring time (encoding rules, building parsers, writing domain logic, generating datasets) and the shipped artifact is deterministic (calculator, monitor, pipeline, structured data). Build-time-AI products have ~100% gross margin, no per-customer inference cost, and are structurally harder to clone with a prompt. Runtime-wrapper products are the opposite on all three.

- **Ideal buyer:** sole decision-maker who already knows they have the problem, finds tools by searching at a trigger moment, buys without talking to anyone. Concretely: SMB owner-operators, niche professionals (landlords, contractors, agencies, merchants), developers. Excluded: enterprise/mid-market (procurement = calls), mass consumer (needs channels this founder won't run).
- **Price point:** $29–$299/mo B2B self-serve, or $50–$500 one-time tied to an urgent event. Math: $10k MRR = 204 customers @ $49 or 50 @ $199. With zero sales calls, 50 customers via one marketplace/SERP niche is realistic; 5,000 @ $9 is a distribution problem this founder historically loses. Fewer customers × higher price, capped by the no-call ceiling (~$300–500/mo before buyers expect a human [I]).
- **Acquisition channel:** must pre-exist. Ranked for this founder: (1) marketplace/directory internal search; (2) high-intent transactional/panic SERP with measurable volume; (3) trigger-event detection + automated 1:1 outreach (pending founder's spam boundary — Q4); (4) product-led artifacts (free scanner/calculator whose output earns links and shares).
- **Sales cycle:** minutes-to-days, fully async. Free tier or trial → self-serve upgrade. No pilots, no security questionnaires.
- **Product complexity:** high internal depth, low surface area. Depth (parsers, domain rules, data pipelines) = moat and solo-friendly. Surface area (many integrations, deep configurability) = support load. Narrow and deep.
- **Support burden:** design target <0.2 tickets/customer/month [I]. Choose products whose failure mode is "report is late," never "your store is down." Nothing in the customer's real-time critical path; batch/scheduled beats live/synchronous.
- **Recurring vs one-time:** recurring strongly preferred — one-time revenue puts the founder back on the acquisition treadmill monthly, which is the known failure mode. Exception: one-time products where an external trigger (deadline cycle, SERP) regenerates demand with zero founder effort.
- **B2B vs consumer:** B2B/prosumer default — 10–50× consumer WTP at equal support cost. Consumer only at deadline-panic moments with SERP acquisition (T6).
- **Reinvestment path** (design for it now): all revenue reinvests, so prefer businesses where money buys growth without personality — marketplace ads, affiliate commissions, wider data coverage — over businesses where growth needs founder presence at any spend level.

## B. Scoring framework (100 pts + vetoes)

Distribution is 50/100 by design — it is this founder's binding constraint, and "market size" hides it.

| # | Criterion | Wt | High score looks like |
|---|---|---|---|
| D1 | Inherent distribution | 25 | Named surface where intent exists today, measurable pre-build (marketplace keyword volume, SERP volume, event counts); position compounds (reviews/backlinks/data) without founder effort |
| D2 | Willingness-to-pay evidence | 15 | Same buyer currently pays for adjacent/worse solutions: public pricing, review counts, template sales, job postings for the manual alternative |
| D3 | Trigger quality | 10 | Urgent, recurring, externally generated, cheaply detectable |
| E1 | Attainable 24-mo profit | 12 | Price × buyers realistically reachable via the named channel (not TAM) ≥ $10k/mo profit |
| E2 | Margin structure | 5 | Gross margin ≥80%; runtime inference ≈ 0 (build-time-AI architecture) |
| E3 | Time to first dollar | 5 | Weeks, not quarters |
| F1 | Zero-touch funnel/support fit | 10 | No call anywhere in funnel; async support plausible at 200+ customers; low exception rate |
| F2 | Solo build/maintain load | 8 | One dev builds in ≤6 weeks, maintains in ≤1 day/week at 200 customers |
| M1 | Moat | 7 | Accumulating data, integration depth, encoded domain gnarl, switching cost |
| M2 | Absorption exposure (inverse) | 3 | Too narrow/boring for platforms and incumbents to bother |

**Hard vetoes** — any one kills a candidate regardless of score:
- V1. Any funnel or support stage requiring calls/demos/in-person — including "enterprise later" as the only path to meaningful revenue.
- V2. No named acquisition surface with pre-existing intent. Test: "where does customer #10 come from without the founder posting daily?" No concrete answer → dead.
- V3. Demand not testable for ≤$50 in ≤14 days without building the product.
- V4. Marginal runtime cost >20% of price at launch pricing.
- V5. Direct collision with a publicly signaled roadmap of the platform that is also the channel.
- V6. Regulated-advice liability (medical/legal/financial filings under founder's name), PII-custody burden, or ToS-violating data acquisition.
- V7. Two-sided liquidity required before side one gets value.
- V8. Buyer must be educated that the problem exists.
- V9. Email motion only works as untargeted spray (>~200 sends per conversion [I]).
- V10. Product sits in the customer's real-time critical path (outage → synchronous support demand).

Gate: a candidate advances only if both models independently score ≥70 and neither finds a veto.

Defending one deliberate choice now: moat is only 10/100. For a solo founder's first $10–30k MRR, "too boring and narrow for anyone with payroll to chase" protects better than novelty, and the defensibility that matters (reviews, listing age, accumulated data) is already rewarded inside D1. If you think this under-weights incumbent risk, bring a specific failure case, not architecture arguments.

## C. Opportunity-terrain map (11 terrains)

**T1. Statutory-deadline compliance for small operators (NYC/NJ-dense).**
- Buyer: small landlords, building owners, property managers, licensees, small employers — sub-$10M operations with no compliance staff.
- Trigger: hard deadlines with fines. NYC examples: LL97 emissions reports (buildings >25k sqft, ~50k covered, $268/tCO2e overage fines [E: dated, verify]), LL152 gas piping (4-yr cycles by district), HPD annual registration, elevator cat-1 tests; NJ annual reports; state equivalents.
- Channel: panic-moment SERP ("[law] deadline fine"); free deadline-checkers earning backlinks; public datasets identify affected parties precisely (enables T7 overlay).
- Model: $99–$499/yr per building/entity for calendar + prep mechanics; or per-filing fees.
- Founder fit: demand regenerated by statute, zero education (violation notices educate), async by nature, rules encoded with build-time AI.
- Risk: per-rule niche size; NYC compliance SaaS incumbents (SiteCompli-class) — but they target large portfolios; check downmarket gap. "Reminder" alone is thin — value must include prep/filing mechanics. Rule-change maintenance.
- Cheapest evidence: NYC Open Data violation/fine counts by law (are fines issued at volume?); SERP volume on deadline queries; 20 forum threads of confused operators for one specific law.

**T2. Platform app marketplaces with native buyer intent (Shopify, Intuit/QuickBooks, Wix, WordPress, Atlassian, Whop, Stripe Apps).**
- Buyer: merchant/SMB already paying the platform; app budget normalized (typical Shopify merchant runs ~6 apps [I]).
- Trigger: operational pain inside a platform workflow; buyer searches the app store first.
- Channel: in-store keyword search + review compounding. Shopify takes 0% of first $1M lifetime app revenue [E: dated 2021 policy, verify].
- Model: $9–$79/mo typical; ops/finance apps sustain $30–$300.
- Founder fit: distribution is literally store search; support async; solo-maintainable if narrow.
- Risk: saturation in obvious categories; platform-native absorption (Shopify Magic etc.); review cold-start; app review delays.
- Cheapest evidence: marketplace keyword volume vs supply; categories where top apps show high installs + sub-4.2 ratings + clustered complaints = demand with bad service. Build nothing until a gap is confirmed.

**T3. Developer-adjacent: OSS/CLI/API with organic dev discovery.**
- Buyer: developers, then their employers; indie devs buying niche APIs (gnarly format parsing, region-specific data).
- Trigger: mid-build "buy vs build" moment.
- Channel: package registries, GitHub search, StackOverflow, API marketplaces — and increasingly LLM recommendations (assistants recommend established libraries; being the canonical answer is a new, uncontested distribution surface worth explicit strategy).
- Model: OSS free → hosted $19–$99/mo; or usage-based API. OSS→paid conversion 1–3% [I].
- Founder fit: founder is the buyer persona; async culture native; credibility without personality.
- Risk: low dev WTP; hyper-crowded generic layers; hosting = ops burden; big-co OSS absorption.
- Cheapest evidence: npm/PyPI download counts of adjacent packages; GitHub issues begging for hosted versions; "is there an API for X" thread density.

**T4. Public-record event streams → monitors, alerts, structured feeds.**
- Buyer: professionals who make money reacting to record changes: contractors (permits), attorneys (dockets, liens), lenders/investors (UCC, foreclosures), sales teams (new licenses, new LLCs).
- Trigger: new record = revenue event for the buyer; recurs forever.
- Channel: programmatic SERP on record-lookup queries (people google case numbers, permit addresses) converting to alert subscriptions; freemium lookups.
- Model: $29–$299/mo per seat/territory; feeds/API above that.
- Founder fit: build-time-heavy (parsers, pipelines — founder-side AI excels), runtime deterministic and near-free; data accumulates into moat; fully async.
- Risk: per-vertical incumbents; source-format churn = maintenance; must pick genuinely public, structured-enough records. Not trap-3: revenue comes from the alert/workflow, not pageviews.
- Cheapest evidence: one vertical — SERP gap on lookup queries + incumbent alert-tool pricing/complaints + 10 practitioner posts showing manual checking behavior.

**T5. Vertical document-wedge automation (one hairy recurring document per industry).**
- Buyer: owner/office manager in one vertical: property-mgmt COIs, freight BOLs/lumper receipts, construction submittals, restaurant supplier invoices.
- Trigger: weekly document pile; the alternative is a part-time clerk ($15–25k/yr).
- Channel: vertical-SaaS integration directories (AppFolio/Buildium/ServiceTitan ecosystems), association vendor lists, trade forums; T7 overlay possible (public events reveal who has the pile).
- Model: $99–$499/mo.
- Founder fit: narrow + deep; batch processing, not real-time (fits support constraint).
- Risk: vertical SaaS ships a native AI feature; SMB verticals often expect phone onboarding (V1 tension — must prove self-serve onboarding); document edge-case support load.
- Cheapest evidence: Indeed job-posting counts for the manual role (paid-pain proxy); integration-directory gap check; 15 operator complaints in trade forums; waitlist page.

**T6. Urgent one-time transactional moments (deadline consumer/prosumer).**
- Buyer: individual days from a deadline: lease signing, security-deposit dispute, ticket contest, permit application, enrollment window.
- Trigger: external countdown; panic search.
- Channel: SERP on the exact panic query; volume and CPC measurable pre-build.
- Model: one-time $20–$150.
- Founder fit: no relationship, no support tail; fully self-serve.
- Risk: chatbot absorption kills pure-information versions — survives only with verified/fresh data, document mechanics, or filing execution. One-time model = perpetual acquisition (acceptable only if SERP does the acquiring). Consumer WTP thin; legal-adjacent liability needs care (V6).
- Cheapest evidence: keyword volume + CPC on panic queries (high CPC = someone profitably buys these clicks); incumbent paid-tool traffic; Reddit panic-post frequency.

**T7. Detectable-event outbound: businesses hit by a public, adverse, timestamped event.** (Channel-defined terrain; contingent on founder's spam boundary — Q4.)
- Buyer: business that just experienced a detectable event: failed health inspection, new lawsuit, review-bomb, expired SSL/broken site, new-LLC formation.
- Trigger: the event itself; relevance window measured in days.
- Channel: automated one-to-one email citing the public event + a free useful artifact (report, checklist); converts on a landing page, no conversation.
- Model: $29–$199/mo monitoring/remediation, or one-time fix.
- Founder fit: pipeline scales with data, not founder time; genuinely 1:1-relevant ≠ spray; async end-to-end.
- Risk: deliverability mechanics; recipient perception; reply rates 1–5% even when relevant [I]; some event classes select distressed non-buyers.
- Cheapest evidence: 50 hand-personalized sends in one event class; measure open/reply/convert. Cost $0. This is the cheapest full-loop demand test available to this founder — useful even if the terrain loses.

**T8. Niche professional calculators/models where the incumbent is a spreadsheet.**
- Buyer: professional running the same calculation every deal: 1031 timelines, prevailing-wage payroll, solar permit packets, freight quotes, film tax credits.
- Trigger: each new deal/job; errors are expensive.
- Channel: SERP (professionals google the calculator), niche forums, template marketplaces — Gumroad/Etsy spreadsheet sales counts are public WTP evidence.
- Model: $19–$99/mo, or $49–$299 one-time templates graduating to SaaS.
- Founder fit: deep domain logic = anti-prompt-wrapper moat; solo-buildable; zero-touch.
- Risk: per-niche ceilings ($1–10k MRR each [I]) — may need 2–3 niches; some have entrenched tools; domain-knowledge acquisition cost per niche.
- Cheapest evidence: Etsy/Gumroad sales counts of niche templates (people already paying for worse versions); keyword volume; forum requests.

**T9. Under-tooled money-platform ecosystems (Whop, Skool, Beehiiv, Substack, Framer, Patreon).**
- Buyer: creator/operator earning on the platform — has revenue, feels tooling gaps daily.
- Trigger: platform lacks a feature; money visibly leaks (churn, failed payments, missing analytics).
- Channel: platform app store where present (Whop); official communities; product-led loops — creator outputs are public, so tools touching output carry attribution naturally.
- Model: $9–$49/mo; commerce-adjacent higher.
- Founder fit: small sharp tools; async; fast iteration.
- Risk: platform ships the feature; creator churn high; per-platform ceiling; API stability.
- Cheapest evidence: feature-request threads with 100+ upvotes in official communities; competitor-tool revenue where public.

**T10. Website/entity obligation scanners → paid monitoring (compliance PLG loop).**
- Buyer: SMB owner or their agency.
- Trigger: law effective dates (state privacy acts rolling out 2025–26 [E: dated]), demand letters, client or payment-processor requirements.
- Channel: free scanner → shareable report → paid monitoring. Scanners earn organic backlinks and agency reuse; SERP spikes at effective dates are schedulable in advance.
- Model: $19–$99/mo monitoring; agency multi-site tiers.
- Founder fit: deterministic runtime; build-time AI encodes the rules; async.
- Risk: generic ends saturated (cookie banners; ADA overlay products are lawsuit bait — avoid); compliance credibility matters; law-tracking maintenance.
- Cheapest evidence: effective-date calendar for next 12 months × affected-entity counts × existing tool coverage gap; SERP trend on law names.

**T11. Aggregation-seeded niche boards/classifieds with structured-data distribution.**
- Buyer: employer/seller in a niche pays to post or feature; seekers free.
- Trigger: recurring hiring/selling need.
- Channel: Google Jobs / rich-result structured data gives new boards immediate SERP surface [E: schema-based]; seed inventory by aggregating public postings with attribution and links out.
- Model: $50–$300/posting or $49–$199/mo employer subscriptions.
- Founder fit: content is data, not prose; async; historically solo-viable economics.
- Risk: tension with veto V7 — mitigated because aggregation gives day-one seeker value and paying posters arrive after traffic, but that tail is real. Niche selection is everything; the job-board graveyard is vast. I expect you to attack this one; it earns its slot by being model-distinct.
- Cheapest evidence: a niche with (a) recurring dedicated hiring, (b) no dominant board, (c) SERP gap on "[niche] jobs"; count of potential paying posters from aggregate volume.

## D. Seductive traps

**Trap 1 — Tools for other AI users (prompt managers, agent frameworks, eval dashboards, wrappers on wrappers).**
Failure mechanism: availability bias. The founder marinates in these problems daily and overestimates the market beyond people-like-him. The buyers with budgets purchase via enterprise sales (veto V1); the self-serve buyers are developers who DIY in a weekend; and platform vendors absorb every successful pattern within 1–2 release cycles — memory, artifacts, evals, agent frameworks, and computer use all went native inside 18 months [E: dated]. Moats depreciate faster than distribution compounds. Diagnostic signature: your best design-partner candidates all have your own job.

**Trap 2 — Install surfaces mistaken for distribution (Chrome extensions, Notion templates, free plugins, GPT-store-style listings).**
Failure mechanism: the compounding metric (installs) is not the paying metric. Free-install surfaces select price-zero users; conversion 0.5–2% [I] at consumer ceilings of $3–8/mo means 10,000 installs ≈ $300–800 MRR before silent churn and store-policy risk. Feels like traction, pays like a hobby. The dev-boilerplate variant swaps install surface for founder-personality distribution — same trap, different mask: the audience generated the revenue, not the product, and this founder won't build the audience.

**Trap 3 — Programmatic SEO content plays without a paying workflow.**
Failure mechanism: scrape → 50k pages → ads/affiliate. Google's helpful-content updates plus AI Overviews compressed informational traffic, and LLMs increasingly answer without a click; even at traffic, nobody pays — ads monetize attention, not need (informational RPMs $10–30/1k sessions [I]). Distinguish from T4: same data, different economics — T4 charges a professional for the change event and workflow; trap-3 shows the record to a drive-by visitor with ads. Test: does anyone pay for the delta? If revenue = pageviews × RPM, it's this trap.

## E. Founder questions (max 5, each reorders terrains)

- **Q1. Industry insider knowledge:** List industries you — or people close to you whose workflows you've seen firsthand — have worked in. Include non-tech jobs, family businesses, hobbies with commercial ecosystems. Reorders T4/T5/T8: vertical choice dominates outcomes there, insider knowledge is the scarcest input, and forum credibility follows it.
- **Q2. Existing distribution assets:** Domains owned, GitHub repos + stars, email lists, prior products with users, professional licenses/certs, platform accounts with history (Shopify partner, Intuit developer, etc.). Even small assets reorder T2/T3/T9 — a 500-star repo or aged domain is a head start $50 can't buy.
- **Q3. Cash timeline:** Is there a monthly-revenue number you need by a date, or is this pure EV-maximization with ≥12 months of patience? Patience favors data-moat terrains (T1/T4); cash pressure favors transactional SERP terrains (T6/T8). The two lists barely overlap.
- **Q4. Outbound boundary:** Is fully automated, one-to-one, event-triggered email to affected businesses (CAN-SPAM-compliant, tens/day, each citing the recipient's specific public event, with a genuinely useful free artifact) inside or outside your definition of spam you won't send? T7 lives or dies here, and it's also the cheapest validation channel for T1/T5.
- **Q5. Liability appetite:** Willing to (a) form an LLC — NJ ~$125 + $75/yr [I: verify]; note NY LLCs carry a publication requirement that can run $1k+ in NYC, so form in NJ — and (b) operate products adjacent to compliance deadlines, where a missed alert has consequences (mitigable with disclaimers, terms, later insurance)? Gates T1/T10, otherwise the strongest structural fits.

## Stakes for Turn 2

Where I expect us to disagree, so we disagree efficiently:
1. **Moat at 10/100.** I claim boring-and-narrow beats novel-and-defensible at this revenue scale. Attack with a specific case where a solo self-serve business died to incumbency before $20k MRR despite owning its channel position.
2. **SEO nuance.** The founder's "SEO is not a thesis" ban should apply to content marketing, not to measurable pre-existing transactional/panic queries — those are checkable for $0 before building. Contest if you disagree.
3. **Build-time vs runtime AI.** V4 pushes candidates toward deterministic runtime artifacts. If you think this over-constrains (e.g., kills legitimate high-margin AI-runtime products), say which terrain it wrongly excludes.
4. **T11 legitimacy** under the two-sided veto.

Proposed Turn 2: both models independently generate 10–15 candidates mapped to terrains, tagged [E]/[I], pre-scored on D1/D2 only (full scoring after the evidence pass). State rubric disagreements as specific weight/veto deltas rather than a competing rubric. No convergence yet.
