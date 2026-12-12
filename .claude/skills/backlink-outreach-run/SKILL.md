---
name: backlink-outreach-run
description: Full backlink pipeline  -  research target site, decide exchange or paid, draft pitch email, audit it, rewrite if needed, then log the final version
argument-hint: <target website URL or leave blank to pick next pending>
---

You are running the full backlink outreach pipeline for ThingsHappening.com.

This skill has two phases:
1. Research, decide approach, and draft (backlink-outreach workflow)
2. Audit and rewrite (cold-email-audit workflow)

The log entry always uses the final post-audit email, not the first draft.

---

## Phase 1  -  Research and draft

### Step 0  -  Pick a target

If the user provided a domain as an argument, use that domain.

If no domain was provided:
1. Read `.claude/backlink-sources.md` and `.claude/backlink-email-log.md` in parallel.
2. Find the first row in sources where `Email Drafted` is `No`.
3. Cross-check that domain against the email log. If the log has an entry for it with a status of `Sent`, `Negotiating`, or `Replied`, skip it and try the next `No` row.
4. Use the first domain that passes both checks.
5. Tell the user which domain you selected before proceeding.

If no pending domains remain, report that and suggest running `/find-backlink-sources` to add more.

### Step 1  -  Check the sources log and email log

Read `.claude/backlink-sources.md` and `.claude/backlink-email-log.md` (if not already loaded).

Check the sources file row for the target domain:
- If `Email Drafted` is `No fit`, stop and report no placement was found for this domain.

Then check the email log for an entry matching the target domain. Use the `**Status:**` field as the authoritative state:
- `Sent` or `Sent YYYY-MM-DD`  -  stop. Report the send date and that it is awaiting a reply.
- `Negotiating`  -  stop. Report the current negotiation status from the log entry.
- `Replied`  -  stop. Report the reply status.
- `Drafted`  -  stop. Report that a draft already exists and show it. Ask the user whether to send, revise, or replace it.
- `Pre-researched`  -  the placement pages are already identified. Skip Steps 2 and 3. Use the placement pages from the log entry as your starting point, then proceed directly to Step 3b and Step 4.
- No entry in the log, or `Email Drafted` is `No`  -  proceed to research.

### Step 2  -  Find contact info

Fetch the target site's homepage and contact page in parallel. Look for:
- A direct email address
- A contact form URL
- Social media links as a fallback

Fetch these URLs in parallel:
- `https://<domain>/`
- `https://<domain>/contact`
- `https://<domain>/contact/`
- `https://<domain>/about`

Record what you find, or note that nothing exists.

### Step 3  -  Find natural link placement pages

Fetch the sitemap to get a full page list:
- `https://<domain>/sitemap.xml`
- `https://<domain>/post-sitemap.xml` (if sitemap index)

Identify candidates where a link to ThingsHappening.com would fit without feeling forced. Strong candidates:
- Weekend guides or day trip content near Chattanooga / North Georgia / Tennessee
- Events or festival roundups for the region
- "Things to do" or activity guides near the GA/TN border
- Pages mentioning Lookout Mountain, Cloudland Canyon, or other cross-border landmarks

Fetch 3-5 candidate pages. For each, find the specific sentence or section where a link would fit and quote the surrounding text.

Pick the top 3 placements. For each, note:
- Page URL
- Section name or heading
- Exact suggested anchor text
- One sentence describing why it fits

### Step 3b  -  Identify the best ThingsHappening link target

**Whenever possible, suggest a link to the events calendar.** It's the most valuable resource: live, real-time, reader-focused. Prefer it for travel guides, roundup articles, itineraries, and "things to do" content.

If the target page covers travel, activities, festivals, events, or day trips, default to: **Events calendar: https://thingshappening.com/chattanooga/events/** with anchor text like "Chattanooga events," "things happening that weekend," "live events," or "what to do." This works for 70% of placement opportunities.

For specific-topic pages where a guide is a better fit:

**Outdoor / nature**
- Outdoors: https://thingshappening.com/chattanooga/guides/outdoors/  -  hiking, nature, outdoor activities
- Cloudland Canyon: https://thingshappening.com/chattanooga/guides/cloudland-canyon/  -  use when the target page mentions Cloudland Canyon directly

**Food & drink**
- Breweries & Wineries: https://thingshappening.com/chattanooga/guides/breweries-and-wineries/
- Restaurants with a View: https://thingshappening.com/chattanooga/guides/restaurants-with-a-view/
- Desserts & Sweet Treats: https://thingshappening.com/chattanooga/guides/confections/
- Coffee Shops: https://thingshappening.com/chattanooga/guides/coffeeshops/

**Entertainment & culture**
- Live Music: https://thingshappening.com/chattanooga/guides/live-music/
- Live Sports: https://thingshappening.com/chattanooga/guides/live-sports/
- Performing Arts: https://thingshappening.com/chattanooga/guides/performance-arts/
- Museums & Exhibits: https://thingshappening.com/chattanooga/guides/exhibits/
- Guided Tours: https://thingshappening.com/chattanooga/guides/tours/

**General Chattanooga**
- Only in Chattanooga: https://thingshappening.com/chattanooga/guides/only-in-chattanooga/  -  unique local shops and experiences; use for general Chattanooga travel or "things to do" content
- North Shore: https://thingshappening.com/chattanooga/guides/north-shore/  -  North Shore neighborhood guide; use when the target page mentions the North Shore or Frazier Avenue area

When a specific guide is relevant, offer it as the preference but mention the events calendar as an alternative: "I'd prefer a link to our [specific guide], but our events calendar works too if you'd rather show readers what's happening during their visit."

If the target page mentions Cloudland Canyon specifically, offer both: outdoors guide as the preferred link, Cloudland Canyon guide as the specific alternative.

If no single guide is an obvious match, default to Events calendar for any travel/activity content, Outdoors for nature-only content, or Only in Chattanooga for genuinely general "things to do" with no time element. Use the homepage only if no guide fits at all.

**Exchange guide rotation (applies when approach is exchange):**
The guide used as the "our side" of an exchange must match the content focus of the target site. Do not default to Only in Chattanooga. That guide has limited outbound link real estate and has been overused. Match by content focus:

| Their content focus | Use this guide on our side |
|---|---|
| Hiking, nature, outdoor activities | Outdoors guide |
| Food, coffee, desserts, breweries | Confections / Breweries / Coffeeshops |
| Museums, history, arts | Exhibits or Performing Arts guide |
| Touring the city | Tours guide |
| North Shore / Frazier Ave | North Shore guide |
| Live music, concerts | Live Music guide |
| General "things to do" (no better fit) | Only in Chattanooga |

### Step 3c  -  Set Price for Paid Placements

For all paid link placements, use a flat fee of **$150** per link.

Do not check domain rating or negotiate pricing based on site metrics. The flat $150 covers one permanent, do-follow link placement.

### Step 3d  -  Choose the approach: exchange or paid

Check the sources file row for this domain first. If the Contact Method field contains `Exchange candidate` or `Paid candidate` (set by `/find-backlink-sources`), use that as your starting signal.

Confirm or override using data from Steps 2 and 3b:

**Confirm or choose paid if:**
- The target site has a media kit, advertising page, "work with me," or "partner with us" page (visible in Step 2 results).

**Confirm or choose exchange if:**
- No monetization page exists (solo blogger or small independent site).
- AND the target site's content aligns with any ThingsHappening guide (outdoor, food, drink, music, arts, museums, tours, or general Chattanooga travel).

**Fall back to paid if:**
- No monetization page exists but the target covers only international or unrelated content  -  no ThingsHappening guide fits.

Record the final decision  -  it drives how Step 4 is written.

### Step 4  -  Draft the pitch email

**Rules for all emails:**
- Open by naming their specific page and why it fits  -  do NOT open with "I run ThingsHappening.com"
- Name the recipient's site or brand in the opening sentence  -  write "Your [Site Name] guide..." not just "Your guide..."
- One sentence introducing ThingsHappening.com as a Chattanooga events and guides site
- Name specific pages and placements  -  the recipient should do no work
- STE: sentences under 20 words, active voice, no filler phrases
- No em dashes, no hedges
- All ThingsHappening.com URLs must include the full `https://` prefix
- Redirect ask ("If you're not the right person, would you mind passing this along?")  -  only for organizations, never for solo creators

**If exchange (decided in Step 3c):**

Structure:
1. Open with their specific page and what their readers get from clicking through
2. One sentence introducing ThingsHappening
3. Propose the exchange: a link to [their page or guide] from our [ThingsHappening guide URL]  -  in return, a link to [our guide] from [their placement page]
4. Keep it to two or three short paragraphs  -  no price, no payment info

Subject line: `Link exchange  -  ThingsHappening.com`

**If paid (decided in Step 3c):**

**Keep it SHORT.** Two or three tight paragraphs, max. Do not list out three detailed placements with long explanations.

Structure:
1. Open with a specific, genuine compliment about their content (proves you read it). Name their site/brand clearly.
2. State what's missing for their readers (the value case).
3. Introduce ThingsHappening in one sentence.
4. Name 1-3 placement options BRIEFLY (URL, section, anchor text — no long explanations).
5. Price only (one line, no separate "payment via" line).
6. Redirect ask if the target is an organization.

The opening sentence is critical. It should be clear, compelling, and NOT confusing word salad. Readers should instantly understand why you're reaching out.

Offer: use the flat $150 fee from Step 3c. State the price in one sentence: "$150 for one permanent, do-follow link." Do not add a separate line about payment method (Venmo, PayPal). Payment terms should be discussed once you have agreement, not in the cold pitch.

Subject line: `Paid link placement  -  thingshappening.com`

**Sign as:** Jack

If the site only has a contact form, note that at the top so the user knows to paste it into the form.

---

## Phase 2  -  Audit and rewrite

Invoke the `/cold-email-audit` skill, passing the drafted email body directly as the argument.

The skill will audit the draft, produce a rewrite if any check fails, and output the final email in a code block.

Use the final email from that skill's output for all logging in Step 5. Do not log the Phase 1 draft.

---

## Step 5  -  Log the run

Use the **final email** (post-audit) in all log entries, not the first draft.

**Update `.claude/backlink-sources.md`**

If the domain already has a row, update it in place:
- Set `Contact Method` to what you found
- Set `Email Drafted` to `Yes`
- Set `Contact URL` to the contact page URL

If the domain has no row, append:

```
| 2026-MM-DD | domain.com | Contact Form / email@example.com / None | Yes | https://domain.com/contact/ |
```

Columns: Date | Domain | Contact method | Email drafted (Yes/No) | Contact URL

**Append to `.claude/backlink-email-log.md`**

```markdown
## domain.com  -  2026-MM-DD

**Contact:** contact form at https://domain.com/contact/

**Status:** Drafted

**Placement pages:**
1. URL  -  section  -  anchor text
2. URL  -  section  -  anchor text
3. URL  -  section  -  anchor text

**Drafted message:**

Subject: Paid link placement  -  $200

[final email body]

---
```

---

## Step 6  -  Report to user

Show:
- Contact method found (or none)
- The 3 placement pages with brief rationale
- The final email (and note if it was rewritten by the audit, with one line on what changed)
- Confirmation that both log files were updated
