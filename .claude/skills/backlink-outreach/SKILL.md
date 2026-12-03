---
name: backlink-outreach
description: Research a target website, find natural link placement pages, decide between link exchange or paid placement, draft the pitch, and log everything
argument-hint: <target website URL>
---

You are researching a website for a backlink opportunity on behalf of ThingsHappening.com — a Chattanooga, TN events and guides site.

## Step 0 — Pick a target

If the user provided a domain as an argument, use that domain.

If no domain was provided:
1. Read `.claude/backlink-sources.md` and `.claude/backlink-email-log.md` in parallel.
2. Find the first row in sources where `Email Drafted` is `No`.
3. Cross-check that domain against the email log. If the log has an entry for it with a status of `Sent`, `Negotiating`, or `Replied`, skip it and try the next `No` row.
4. Use the first domain that passes both checks.
5. Tell the user which domain you selected before proceeding.

If no pending domains remain, report that and suggest running `/find-backlink-sources` to add more.

## Step 1 — Check the sources log and email log

Read `.claude/backlink-sources.md` and `.claude/backlink-email-log.md` (if not already loaded).

Check the sources file row for the target domain:
- If `Email Drafted` is `No fit`, stop and report no placement was found for this domain.

Then check the email log for an entry matching the target domain. Use the `**Status:**` field as the authoritative state:
- `Sent` or `Sent YYYY-MM-DD` — stop. Report the send date and that it is awaiting a reply.
- `Negotiating` — stop. Report the current negotiation status from the log entry.
- `Replied` — stop. Report the reply status.
- `Drafted` — stop. Report that a draft already exists and show it. Ask the user whether to send, revise, or replace it.
- `Pre-researched` — the placement pages are already identified. Skip Steps 2 and 3. Use the placement pages from the log entry as your starting point, then proceed directly to Step 3b and Step 4.
- No entry in the log, or `Email Drafted` is `No` — proceed to research.

## Step 2 — Find contact info

Fetch the target site's homepage and contact page. Look for:
- A direct email address
- A contact form URL
- Social media links that could substitute for direct contact

Record whatever you find — or note that none exists.

Fetch these URLs in parallel:
- `https://<domain>/`
- `https://<domain>/contact`
- `https://<domain>/contact/`
- `https://<domain>/about`

## Step 3 — Find natural link placement pages

Fetch the sitemap to get a full page list:
- `https://<domain>/sitemap.xml`
- `https://<domain>/post-sitemap.xml` (if sitemap index)

From the page list, identify candidates where a link to ThingsHappening.com would fit without feeling forced. Strong candidates:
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

## Step 3b — Identify the best ThingsHappening link target

Based on the target site's content, pick the most relevant ThingsHappening.com guide to link to. Guides are almost always a better fit than the homepage.

Available guides:

**Outdoor / nature**
- Outdoors: thingshappening.com/chattanooga/guides/outdoors/ — hiking, nature, outdoor activities
- Cloudland Canyon: thingshappening.com/chattanooga/guides/cloudland-canyon/ — use when the target page mentions Cloudland Canyon directly

**Food & drink**
- Breweries & Wineries: thingshappening.com/chattanooga/guides/breweries-and-wineries/
- Restaurants with a View: thingshappening.com/chattanooga/guides/restaurants-with-a-view/
- Desserts & Sweet Treats: thingshappening.com/chattanooga/guides/confections/
- Coffee Shops: thingshappening.com/chattanooga/guides/coffeeshops/

**Entertainment & culture**
- Live Music: thingshappening.com/chattanooga/guides/live-music/
- Live Sports: thingshappening.com/chattanooga/guides/live-sports/
- Performing Arts: thingshappening.com/chattanooga/guides/performance-arts/
- Museums & Exhibits: thingshappening.com/chattanooga/guides/exhibits/
- Guided Tours: thingshappening.com/chattanooga/guides/tours/

**General Chattanooga**
- Only in Chattanooga: thingshappening.com/chattanooga/guides/only-in-chattanooga/ — unique local shops and experiences; use for general Chattanooga travel or "things to do" content

If the target page mentions Cloudland Canyon specifically, offer both: outdoors guide as the preferred link, Cloudland Canyon guide as the specific alternative. Use this language: "I'd prefer a link to our outdoors guide (URL) — it covers all Chattanooga outdoor activities. Our Cloudland Canyon guide (URL) is a natural fit too if you'd rather keep it specific."

If no single guide is an obvious match, default to Only in Chattanooga or Outdoors. Use the homepage only if no guide fits at all.

## Step 3c — Check Domain Rating

Look up the target domain's DR before deciding on a price.

**If Ahrefs MCP tools are available in this session:**
Call the domain metrics tool for the target domain and read the DR value.

**If Ahrefs MCP is not available:**
Try DataForSEO domain metrics tools if available. Otherwise, note DR as unknown and default to the lowest tier.

**Pricing tiers (paid placements only):**

| DR | Offer |
|---|---|
| 0-20 | Skip paid. Offer exchange instead. If no exchange fit exists, max $25-50. |
| 21-40 | $75-100 |
| 41-60 | $150-200 |
| 60+ | Negotiate. Start at $200, go higher based on traffic and niche relevance. |

Record the DR and the offer price. Use this price in Step 4. Do not default to $200.

## Step 3d — Choose the approach: exchange or paid

Check the sources file row for this domain first. If the Contact Method field contains `Exchange candidate` or `Paid candidate` (set by `/find-backlink-sources`), use that as your starting signal.

Confirm or override using data from Steps 2 and 3b:

**Confirm or choose paid if:**
- The target site has a media kit, advertising page, "work with me," or "partner with us" page (visible in Step 2 results).

**Confirm or choose exchange if:**
- No monetization page exists (solo blogger or small independent site).
- AND the target site's content aligns with any ThingsHappening guide (outdoor, food, drink, music, arts, museums, tours, or general Chattanooga travel).

**Fall back to paid if:**
- No monetization page exists but the target covers only international or unrelated content — no ThingsHappening guide fits.

Record the final decision — it drives how Step 4 is written.

## Step 4 — Draft the pitch email

**Rules for all emails:**
- Open by naming their specific page and why it fits — do NOT open with "I run ThingsHappening.com"
- Name the recipient's site or brand in the opening sentence — write "Your [Site Name] guide..." not just "Your guide..."
- One sentence introducing ThingsHappening.com as a Chattanooga events and guides site
- Name specific pages and placements — the recipient should do no work
- STE: sentences under 20 words, active voice, no filler phrases
- No em dashes, no hedges
- Redirect ask ("If you're not the right person, would you mind passing this along?") — only for organizations, never for solo creators

**If exchange (decided in Step 3c):**

Structure:
1. Open with their specific page and what their readers get from clicking through
2. One sentence introducing ThingsHappening
3. Propose the exchange: a link to [their page or guide] from our [ThingsHappening guide URL] — in return, a link to [our guide] from [their placement page]
4. Keep it to two or three short paragraphs — no price, no payment info

Subject line: `Link exchange — ThingsHappening.com`

**If paid (decided in Step 3c):**

Structure:
1. Open with their specific page and why it fits
2. One sentence introducing ThingsHappening
3. The specific link proposed (from Step 3b), with the placement location named
4. Additional placement options if relevant
5. Redirect ask if the target is an organization

Offer: use the price from Step 3c based on DR. State the price directly in the email body.

Subject line: `Paid link placement — thingshappening.com`

**Sign as:** Jack Byrum, jack@thingshappening.com

If the site only has a contact form (no email), note that at the top of the draft so the user knows to paste it into the form.

## Step 5 — Log the run

**Update `.claude/backlink-sources.md`**

If the domain already has a row (e.g. a Pending row added earlier), update that row in place:
- Set `Contact Method` to what you found
- Set `Email Drafted` to `Yes`
- Set `Contact URL` to the contact page URL

If the domain has no row yet, append a new one:

```
| 2026-MM-DD | domain.com | Contact Form / email@example.com / None | Yes | https://domain.com/contact/ |
```

Columns: Date | Domain | Contact method | Email drafted (Yes/No) | Contact URL

**Append to `.claude/backlink-email-log.md`**

Add a new entry at the bottom:

```markdown
## domain.com — 2026-MM-DD

**Contact:** contact form at https://domain.com/contact/

**Status:** Drafted

**Placement pages:**
1. URL — section — anchor text
2. URL — section — anchor text
3. URL — section — anchor text

**Drafted message:**

Subject: Paid link placement — $200

[full email body]

---
```

## Step 6 — Report to user

Show:
- Contact method found (or none)
- The 3 placement pages with brief rationale
- The full drafted email / form message
- Confirmation that both log files were updated
