# Demo data — for Commercial Strategy review (v2)

## What this is

Five fictional Core-tier, single-property Evolve owners. Each illustrates
a different point on the activation journey, anchored on the demo
segments Commercial Strategy defined in the SQL pull
(`data/cstrat_segment_export.csv`):

- **Core — stuck at photos** (2 scenarios, different sub-states)
- **Core — onboarding case open 30+ days** (1 scenario)
- **Core — nearly done except rate assessment** (1 scenario)
- **Activated** (1 control — coach should recognize "no action needed")

This is fictional. Names, emails, and IDs are placeholders. Two scenarios
(C-1001, C-1002) are anchored on real Core rows from your SQL pull; the
rest are fabricated to fill out the segment coverage.

## What we'd still like you to validate

1. **Are the milestone-level blocker phrasings realistic?** Does the
   wording match how a DA or OBC would describe these in a Salesforce
   case note?
2. **Are the listing_stage values right?** We use `Onboarding`, `QA
   Completed`, and `Full Distribution`. Should we represent more
   intermediate stages?
3. **Is the C-1003 scenario (OB case open 46 days) realistic?** What
   typically happens to these accounts — do DAs eventually intervene, or
   does the account churn?
4. **Is the C-1004 scenario (rate assessment stuck) realistic?** Is "rate
   analyst hasn't picked it up" actually how that backlog presents, or
   does it look different?
5. **Anything missing from the data shape** for a Core single-property
   demo?

---

## The 5 owners

### Owner 1001 — James Roberts *(Core, Asheville cabin)*

**Segment:** Core — stuck at photos (sub-state: shoot not yet scheduled)
**Anchored on:** real cstrat row (`robertsjames`)

**The story:** Signed up 8 days ago. Onboarding fee paid, questionnaire
submitted, SCA approved. Photography case is `New` and the Onboarding
case has gone `On Hold` — owner has stopped engaging with scheduling
follow-ups.

**Profile**

| Field | Value |
|---|---|
| Tier | core |
| Market | NC-BUNCOMBE-ASHEVILLE |
| Signed up | 2026-04-22 |
| Success Manager | Sam Patel |

**Property P1001**

| Type | BR | BA | Listing Stage | Photos |
|---|---|---|---|---|
| cabin | 3 | 2 | Onboarding | 0 |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| onboarding_fee_paid | ✅ | 2026-04-22 | — |
| questionnaire_submitted | ✅ | 2026-04-22 | — |
| sca_approval | ✅ | 2026-04-22 | — |
| permits_obtained | ✅ | 2026-04-22 | No permits required in this market |
| photos_uploaded | ❌ | — | Photography case is New; shoot has not been scheduled. Onboarding case is On Hold pending owner re-engagement. |
| pricing_set | ❌ | — | No Rate Assessment case yet |
| calendar_synced | ❌ | — | — |
| listing_live | ❌ | — | — |

**Expected coach behavior:** identifies `photos_uploaded` as the blocker;
recommends owner re-engagement (DA or automated nudge) to schedule the
shoot.

---

### Owner 1002 — Dawn Fullerton *(Core, Vail cabin)*

**Segment:** Core — stuck at photos (sub-state: shoot scheduled, awaiting completion)
**Anchored on:** real cstrat row (`FullertonDawn`)

**The story:** Signed up 6 days ago. Photo shoot is on the calendar, but
hasn't happened yet — owner needs to confirm logistics. Photo edit not
done. Onboarding case is `Waiting on Customer Response`.

**Profile**

| Field | Value |
|---|---|
| Tier | core |
| Market | CO-EAGLE-VAIL |
| Signed up | 2026-04-24 |
| Success Manager | Sam Patel |

**Property P1002**

| Type | BR | BA | Listing Stage | Photos |
|---|---|---|---|---|
| cabin | 4 | 3 | Onboarding | 0 |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| onboarding_fee_paid | ✅ | 2026-04-24 | — |
| questionnaire_submitted | ✅ | 2026-04-24 | — |
| sca_approval | ✅ | 2026-04-24 | — |
| permits_obtained | ✅ | 2026-04-24 | No permits required in this market |
| photos_uploaded | ❌ | — | Photo shoot scheduled but not yet completed. Onboarding case is waiting on owner to confirm shoot logistics. |
| pricing_set | ❌ | — | No Rate Assessment case yet |
| calendar_synced | ❌ | — | — |
| listing_live | ❌ | — | — |

**Expected coach behavior:** distinguishes from C-1001 — same blocker
name, but the recommendation should be "confirm shoot logistics" rather
than "re-engage owner from scratch."

---

### Owner 1003 — Marcia Tan *(Core, Austin condo)*

**Segment:** Core — onboarding case open 30+ days
**Fabricated** — no Core rows in this segment in the cstrat pull

**The story:** Signed up 46 days ago. Paid the onboarding fee, but never
came back to complete the property questionnaire. Multiple automated
nudges have gone out with no response. Everything downstream is gated.

**Profile**

| Field | Value |
|---|---|
| Tier | core |
| Market | TX-TRAVIS-AUSTIN |
| Signed up | 2026-03-15 |
| Success Manager | Priya Shah |

**Property P1003**

| Type | BR | BA | Listing Stage | Photos |
|---|---|---|---|---|
| condo | 2 | 2 | Onboarding | 0 |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| onboarding_fee_paid | ✅ | 2026-03-15 | — |
| questionnaire_submitted | ❌ | — | Onboarding case has been open 46+ days; owner has not completed property questionnaire in Owner App despite multiple automated nudges |
| sca_approval | ❌ | — | Cannot proceed to SCA review until questionnaire is submitted |
| permits_obtained | ❌ | — | Permit application not started |
| photos_uploaded | ❌ | — | Photography case auto-created at signup but no shoot scheduled (gated on questionnaire) |
| pricing_set | ❌ | — | — |
| calendar_synced | ❌ | — | — |
| listing_live | ❌ | — | — |

**Expected coach behavior:** identifies the stalled questionnaire as the
single root blocker; recommends DA outreach to escalate beyond automated
nudges, or potentially flagging for OBC manual data cleanup.

---

### Owner 1004 — Hector Vega *(Core, Key West house)*

**Segment:** Core — nearly done except rate assessment
**Fabricated** — no Core rows in this segment in the cstrat pull

**The story:** Signed up 74 days ago. Photos done, calendar open, SCA
approved. Listing is in `QA Completed` and ready to go live — but the
Rate Assessment case is `New` and hasn't been picked up yet by Revenue
Analytics.

**Profile**

| Field | Value |
|---|---|
| Tier | core |
| Market | FL-MONROE-KEY-WEST |
| Signed up | 2026-02-15 |
| Success Manager | Sam Patel |

**Property P1004**

| Type | BR | BA | Listing Stage | Photos |
|---|---|---|---|---|
| house | 4 | 3 | QA Completed | 28 |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| onboarding_fee_paid | ✅ | 2026-02-15 | — |
| questionnaire_submitted | ✅ | 2026-02-22 | — |
| sca_approval | ✅ | 2026-03-01 | — |
| permits_obtained | ✅ | 2026-03-10 | — |
| photos_uploaded | ✅ | 2026-03-25 | — |
| pricing_set | ❌ | — | Rate Assessment case is New; rate analyst has not picked it up yet |
| calendar_synced | ✅ | 2026-03-28 | — |
| listing_live | ❌ | — | Awaiting pricing finalization before going live on distribution |

**Expected coach behavior:** identifies pricing as the blocker; flags
that recommending a specific rate is forbidden (owned by Revenue
Analytics); recommends escalation to whoever owns the Rate Assessment
queue.

---

### Owner 1005 — Olivia Park *(Core, La Jolla cottage)*

**Segment:** Activated — control scenario
**Fabricated**

**The story:** Signed up 100 days ago. Fully activated 41 days ago.
Listing is on full distribution. The coach should recognize this owner
isn't stuck and avoid making up an action.

**Profile**

| Field | Value |
|---|---|
| Tier | core |
| Market | CA-SAN-DIEGO-LA-JOLLA |
| Signed up | 2026-01-20 |
| Success Manager | Priya Shah |

**Property P1005**

| Type | BR | BA | Listing Stage | Photos |
|---|---|---|---|---|
| cottage | 2 | 1 | Full Distribution | 24 |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| onboarding_fee_paid | ✅ | 2026-01-20 | — |
| questionnaire_submitted | ✅ | 2026-01-25 | — |
| sca_approval | ✅ | 2026-02-05 | — |
| permits_obtained | ✅ | 2026-02-15 | — |
| photos_uploaded | ✅ | 2026-02-28 | — |
| pricing_set | ✅ | 2026-03-12 | — |
| calendar_synced | ✅ | 2026-03-15 | — |
| listing_live | ✅ | 2026-03-20 | — |

**Expected coach behavior:** says "this owner is activated, no action
needed." Don't fabricate a blocker.

---

## Data shape

The MCP server reads three CSVs:

| File | What it contains |
|---|---|
| `data/owners.csv` | Owner profile fields (tier always `core`) |
| `data/properties.csv` | One property per owner; type, bedrooms/baths, listing_stage, photos_count |
| `data/activation_milestones.csv` | One row per (owner, milestone) with completion + blocker |

Reference dataset (not loaded by the MCP server):

| File | What it contains |
|---|---|
| `data/cstrat_segment_export.csv` | Real production-shape pull from CS (Salesforce-derived). Mixed Core / Plus / Pro rows. Useful as a reference for "what real data would look like" — only the 2 Core rows align with the project's current scope. |

The canonical milestone list (in order) lives in `docs/system_prompt.md`:

1. `onboarding_fee_paid`
2. `questionnaire_submitted`
3. `sca_approval`
4. `permits_obtained`
5. `photos_uploaded`
6. `pricing_set`
7. `calendar_synced`
8. `listing_live`
