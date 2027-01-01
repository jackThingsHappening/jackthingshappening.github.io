---
name: refresh-festivals
description: Find stale festival pages and update them with current dates and details
---

You are refreshing annual festival pages on the ThingsHappening site. Festival dates change every year. This skill finds pages that have gone stale and updates them.

## Step 1 — Get today's date

Run `date +%Y-%m-%d` via Bash.

## Step 2 — Find stale festival pages

Read every `.mdx` file in `src/pages/chattanooga/events/festivals/`.

A file is stale if any of these are true:
- All dates in `eventDates` are in the past (before today)
- `eventDates` is missing or commented out (e.g. `# eventDates: []`)

Build a list of stale files. If none are stale, print "All festival pages are current." and stop.

## Step 3 — Refresh each stale page

For each stale file:

### A — Fetch the event website

Read the file's `eventLink` frontmatter field. Use WebFetch on that URL to find:
- The next confirmed event date or date range
- Any updated venue, address, or cost details
- 2–3 new details worth adding to the body (new headliners, format changes, milestone year, etc.)

If the site blocks fetching or has no new dates yet, skip this file and add it to the "needs manual check" list. Do not guess dates.

### B — Update the MDX file

If a confirmed next date was found:

1. Update `eventDates` with the new date(s) in `YYYY-MM-DD` format. Remove any comment marker if `eventDates` was commented out.
2. Update `seoDescription` to reflect the new year and date.
3. If the body copy references the old year or old dates, update those references.
4. If the fetch surfaced a genuinely new detail (new headliner, venue change, milestone anniversary), add one sentence to the body. Do not pad — only add if it improves the page.
5. Leave `published: true` as-is. Do not change any other frontmatter fields.

Follow the writing rules:
- Short sentences — 20 words or fewer
- Active voice only
- No em dashes
- No filler openers

## Step 4 — Commit

If any files were updated:

```bash
git add src/pages/chattanooga/events/festivals/
git commit -m "chore: refresh festival dates — {list updated event names}"
git push origin main
```

## Step 5 — Report

Print:
- Updated: list each file changed and the new date(s)
- Skipped: list each file that had no confirmed next date yet, with a note to check back
- No changes needed: if all pages were already current
