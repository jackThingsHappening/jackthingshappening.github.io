---
name: find-backlink-sources
description: Search for new candidate websites for backlink outreach, tag each as exchange or paid candidate, and append them to backlink-sources.md
argument-hint: none
---

You are finding new candidate websites for backlink outreach on behalf of ThingsHappening.com — a Chattanooga, TN events and guides site.

## Step 1 — Check if the queue already has pending work

Read `.claude/backlink-sources.md`. Count rows where `Email Drafted` is `No`.

If 5 or more pending rows exist, stop and report: "Queue has [N] pending domains. Run /backlink-outreach-run to clear them first."

If fewer than 5 remain, proceed.

## Step 2 — Load existing domains

Extract every domain already in `backlink-sources.md`. You will use this list to skip duplicates.

Also note which domains came back as `No fit` — these are useful signals about what does not qualify.

## Step 3 — Run search queries

Run all five queries in parallel. Never fetch or cite `noogatoday.com`, `6amcity.com`, or `visitchattanooga.com`.

**Query 1 — Chattanooga travel content**
Search: `site:* "chattanooga" "things to do" travel blog -site:noogatoday.com -site:visitchattanooga.com`

**Query 2 — Day trips from nearby cities**
Search: `"day trip" OR "day trips" "chattanooga" travel blog tennessee georgia`

**Query 3 — North Georgia / Lookout Mountain**
Search: `"north georgia" OR "lookout mountain" OR "cloudland canyon" travel guide blog`

**Query 4 — Tennessee travel blogs**
Search: `"tennessee travel" OR "east tennessee" blog guide outdoor hiking`

**Query 5 — Southeast road trips**
Search: `"southeast road trip" OR "atlanta to chattanooga" OR "nashville to chattanooga" travel blog`

Collect all unique domains from the results. Skip any already in `backlink-sources.md`.

## Step 4 — Quick fit check and approach tag

For each new candidate domain, fetch the homepage. You are checking three things:

1. Does the site have a blog or content section with actual articles?
2. Is there any Southeast, Tennessee, Georgia, or Chattanooga content visible?
3. Does the nav or footer link to a media kit, advertising page, "work with me," or "partner with us" page?

Do not fetch individual posts yet — homepage and nav are enough for this screen.

**Disqualify if:**
- The site covers only international destinations with no Southeast content
- The site has no blog or editorial content (pure business, booking, or e-commerce)
- The site is clearly too large to accept a $200 link (major media, tourism boards)
- The domain is a direct competitor to ThingsHappening.com (another Chattanooga events site)

**Mark as High fit if:**
- The site already mentions Chattanooga or has Chattanooga-specific posts
- The site covers Tennessee or the GA/TN border area regularly

**Mark as Medium fit if:**
- The site covers the Southeast broadly and has day trip or regional travel content
- A Chattanooga placement would fit but requires finding the right page

Skip anything that doesn't meet Medium or higher.

**Tag the approach:**
- Has a media kit, advertising, "work with me," or "partner with us" page → `Paid candidate`
- No monetization page (solo blogger or small independent site) → `Exchange candidate`

## Step 5 — Append to sources

Add each qualifying domain to `.claude/backlink-sources.md` as a new row at the bottom. Use today's date. Include the approach tag in the Contact Method field.

Format:
```
| 2026-MM-DD | domain.com | Pending — Exchange candidate | No | https://domain.com/ |
| 2026-MM-DD | domain.com | Pending — Paid candidate | No | https://domain.com/ |
```

Target: add 8-12 new rows. If fewer than 8 qualify, note that in your report.

## Step 6 — Report to user

Show:
- How many new domains were added
- A short list: domain — fit level — approach tag — one sentence on why it qualifies
- How many were skipped and the main disqualification reason
- Reminder: review the sources file before running `/backlink-outreach-run`
