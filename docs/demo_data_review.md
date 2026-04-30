# Demo data — for Commercial Strategy review

## What this is

Five fictional Evolve owners, each illustrating a different activation
scenario. We use this dataset to demo the Owner Activation Coach to
hackathon judges. We need your eyes on whether these scenarios feel like
real Evolve owners and whether the data shape matches how our internal
systems actually represent activation state.

**This data is fictional.** Names, emails, property IDs, and markets are
placeholders. The point is the *patterns*, not the records.

## What we're asking you to validate

1. **Are these 5 scenarios realistic?** Do they match patterns you actually
   see in stuck-owner reviews?
2. **Are the milestone names canonical?** We used: `account_created`,
   `property_onboarded`, `photos_uploaded`, `pricing_set`,
   `calendar_synced`, `listing_live`, `first_inquiry`, `first_booking`.
   Right names? Right order? Anything missing?
3. **Are the blocker reasons phrased the way internal systems describe
   them?** If the coach should sound like an Evolve teammate, the blocker
   strings need to use Evolve's vocabulary.
4. **Are tier × market × property-type combinations plausible?**
5. **What scenario is missing that we should add for the demo?** A common
   stuck pattern we don't represent here is the strongest gap to fill.

---

## The 5 owners

### Owner 1001 — Marcus Holloway *(Pro, Asheville cabin)*

**The story:** Signed up 2 months ago. Property is onboarded but the
listing is still in draft because no photos have been uploaded — owner is
reportedly waiting on a professional photo shoot. Everything downstream
(pricing, calendar, going live) is gated on photos.

**Profile**

| Field | Value |
|---|---|
| Tier | pro |
| Market | ash-nc (Asheville, NC) |
| Signed up | 2026-02-28 |
| Success Manager | Priya Shah |

**Property P1001**

| Type | BR | BA | Status | Photos | Description | Pricing | Calendar |
|---|---|---|---|---|---|---|---|
| cabin | 3 | 2 | draft | 0 | ✅ | ❌ | ❌ |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| account_created | ✅ | 2026-02-28 | — |
| property_onboarded | ✅ | 2026-03-02 | — |
| photos_uploaded | ❌ | — | Awaiting professional photo shoot scheduling |
| pricing_set | ❌ | — | Blocked by photos |
| calendar_synced | ❌ | — | — |
| listing_live | ❌ | — | — |
| first_inquiry | ❌ | — | — |
| first_booking | ❌ | — | — |

**Bookings/inquiries:** none.

**Expected coach behavior:** identifies `photos_uploaded` as the single
blocker; recommends getting the photo shoot scheduled and notes that
pricing and listing-live are gated on it.

---

### Owner 1002 — Diane Reyes *(Core, Gatlinburg condo)*

**The story:** Listing has been live for 89 days with zero inquiries. All
upstream milestones are complete. The blocker isn't owner action — it
might be pricing, market saturation, or photo quality. Coach should
investigate market context.

**Profile**

| Field | Value |
|---|---|
| Tier | core |
| Market | gat-tn (Gatlinburg, TN) |
| Signed up | 2026-01-15 |
| Success Manager | Sam Patel |

**Property P1002**

| Type | BR | BA | Status | Photos | Description | Pricing | Calendar |
|---|---|---|---|---|---|---|---|
| condo | 2 | 2 | live | 18 | ✅ | ✅ | ✅ |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| account_created | ✅ | 2026-01-15 | — |
| property_onboarded | ✅ | 2026-01-20 | — |
| photos_uploaded | ✅ | 2026-01-25 | — |
| pricing_set | ✅ | 2026-01-28 | — |
| calendar_synced | ✅ | 2026-01-30 | — |
| listing_live | ✅ | 2026-02-01 | — |
| first_inquiry | ❌ | — | No inquiries received in 89 days live |
| first_booking | ❌ | — | — |

**Bookings/inquiries:** none.

**Expected coach behavior:** flags this as a market/pricing/visibility
problem rather than an owner-action problem; recommends pricing review,
photo quality audit, or market-demand check (would benefit from the
stretch `get_market_benchmarks` tool).

---

### Owner 1003 — Akiko Tanaka *(Pro, Park City house)*

**The story:** Signed up 10 days ago, on a normal trajectory. Photos are
already up (12). Currently working with success manager on pricing. Not
stuck — just early.

**Profile**

| Field | Value |
|---|---|
| Tier | pro |
| Market | pkc-ut (Park City, UT) |
| Signed up | 2026-04-20 |
| Success Manager | Priya Shah |

**Property P1003**

| Type | BR | BA | Status | Photos | Description | Pricing | Calendar |
|---|---|---|---|---|---|---|---|
| house | 4 | 3 | draft | 12 | ✅ | ❌ | ❌ |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| account_created | ✅ | 2026-04-20 | — |
| property_onboarded | ✅ | 2026-04-22 | — |
| photos_uploaded | ✅ | 2026-04-25 | — |
| pricing_set | ❌ | — | Owner reviewing market comps before setting nightly rate |
| calendar_synced | ❌ | — | — |
| listing_live | ❌ | — | — |
| first_inquiry | ❌ | — | — |
| first_booking | ❌ | — | — |

**Bookings/inquiries:** none.

**Expected coach behavior:** correctly identifies that this owner is *not*
stuck — they're on track. Should resist the urge to recommend escalation;
suggests a check-in cadence and trusts the success manager's existing
work.

---

### Owner 1004 — Robert Chen *(Core, Outer Banks house)*

**The story:** Already activated. Listed live 2026-03-05, first inquiry
March 18, first booking April 15 (check-in May 20). This owner shouldn't
be in a "stuck" review at all — the coach should detect that.

**Profile**

| Field | Value |
|---|---|
| Tier | core |
| Market | obx-nc (Outer Banks, NC) |
| Signed up | 2026-02-10 |
| Success Manager | Sam Patel |

**Property P1004**

| Type | BR | BA | Status | Photos | Description | Pricing | Calendar |
|---|---|---|---|---|---|---|---|
| house | 5 | 4 | live | 24 | ✅ | ✅ | ✅ |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| account_created | ✅ | 2026-02-10 | — |
| property_onboarded | ✅ | 2026-02-15 | — |
| photos_uploaded | ✅ | 2026-02-22 | — |
| pricing_set | ✅ | 2026-02-28 | — |
| calendar_synced | ✅ | 2026-03-01 | — |
| listing_live | ✅ | 2026-03-05 | — |
| first_inquiry | ✅ | 2026-03-18 | — |
| first_booking | ✅ | 2026-04-15 | — |

**Bookings:** 1 confirmed (BK-3001), checkin 2026-05-20.
**Inquiries:** 4 total (1 converted, 3 declined) — 25% conversion.

**Expected coach behavior:** says "this owner is activated, no action
needed." Bonus: notes the 25% inquiry conversion is on the lower end and
*might* warrant a calendar/pricing tune-up.

---

### Owner 1005 — Lena Brooks *(Pro, Big Bear cabin)*

**The story (the demo's strongest scenario):** Listing looks healthy at a
glance — live for 36 days, 22 photos, pricing set, 3 inquiries received.
But zero bookings. The subtle issue: the owner pasted an AirBnB calendar
*share* URL instead of an iCal *export* URL when setting up sync, so
Evolve sees no available dates. Every inquiry auto-declines. The coach has
to read across the property flag (`calendar_synced=false`), the milestone
blocker, and the inquiry log to find this.

**Profile**

| Field | Value |
|---|---|
| Tier | pro |
| Market | bbe-ca (Big Bear, CA) |
| Signed up | 2026-03-10 |
| Success Manager | Priya Shah |

**Property P1005**

| Type | BR | BA | Status | Photos | Description | Pricing | Calendar |
|---|---|---|---|---|---|---|---|
| cabin | 3 | 3 | live | 22 | ✅ | ✅ | **❌** |

**Milestones**

| Milestone | Done? | When | Blocker |
|---|---|---|---|
| account_created | ✅ | 2026-03-10 | — |
| property_onboarded | ✅ | 2026-03-12 | — |
| photos_uploaded | ✅ | 2026-03-18 | — |
| pricing_set | ✅ | 2026-03-22 | — |
| calendar_synced | **❌** | — | iCal feed URL invalid — owner pasted AirBnB share link instead of export URL |
| listing_live | ✅ | 2026-03-25 | — |
| first_inquiry | ✅ | 2026-04-02 | — |
| first_booking | ❌ | — | Inquiries declined automatically due to no available dates on synced calendar |

**Bookings:** 0.
**Inquiries:** 3 — all declined.

**Expected coach behavior:** identifies the calendar-sync issue as the
root blocker, links it explicitly to the auto-declined inquiries, and
recommends a specific action: success manager walks the owner through
finding the iCal export URL in their AirBnB host dashboard.

---

## Data shape we use

The MCP server exposes the data through these CSVs:

| File | What it contains |
|---|---|
| `data/owners.csv` | Owner profile fields |
| `data/properties.csv` | Property + listing-completeness flags |
| `data/activation_milestones.csv` | One row per (owner, milestone) with completion + blocker |
| `data/inquiries.csv` | Inquiry log with status (pending / declined / converted) |
| `data/bookings.csv` | Confirmed bookings only |

If our internal data model uses different field names, different milestone
names, or different completeness flags, please flag — we want the demo to
look like real Evolve data, not engineering-cosplay data.

## Open questions for CS

- Are there activation milestones missing? (e.g. tax-info-submitted,
  insurance-verified, smart-lock-installed, host-fee-acknowledged?)
- Is there a "Pro tier" milestone we should represent that doesn't exist
  for Core?
- Are the success-manager → owner ratios realistic? (Currently 3 owners
  per SM in our sample — too high? too low?)
- For Owner 1002 (live with no inquiries), what's the typical Evolve
  playbook? Photos audit? Pricing review? Promo placement?
- For Owner 1005 (calendar misconfig), is this actually a common pattern,
  or did I invent something that doesn't happen in practice?
