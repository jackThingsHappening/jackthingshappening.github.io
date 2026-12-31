---
name: new-events
description: Crawl a local business website and refresh event MDX files — handles both recurring series and one-off calendar events
argument-hint: <business-slug>
---

You are executing the **new-events** content pipeline for this Astro site.

## Goal
Fetch upcoming events from a local business website and update the relevant MDX files under `src/pages/chattanooga/events/`.

## Step 1 — Load config
Read the config file at `.claude/event-sources/$ARGUMENTS.json`.

All configs have:
- `name` — human-readable business name
- `url` — the page to crawl (may be overridden per-section in mixed configs)
- `type` — `"recurring"`, `"calendar"`, or `"mixed"`

**If `type` is `"recurring"`**: follow Workflow A only.
**If `type` is `"calendar"`**: follow Workflow B only.
**If `type` is `"mixed"`**: fetch the page once, then run both Workflow A and Workflow B against the same content. The config will have a `recurring` object (containing `events`) and a `calendar` object (containing `outputDir`, `slugPrefix`, `defaultFrontmatter`). Top-level `url` is shared unless a section overrides it.

---

## Step 2 — Check robots.txt

Before fetching any page, check whether crawling is permitted.

1. Derive the robots.txt URL from `url` (e.g. `https://example.com/robots.txt`)
2. Fetch it with WebFetch
3. Parse the file for `User-agent: *` and `User-agent: Claude` blocks — check both
4. If the target path (or a parent path) appears under a `Disallow:` directive, **stop and report** that the site disallows crawling — do not proceed with any fetching
5. If robots.txt is unreachable (404 or connection error), treat as permitted and continue
6. If robots.txt exists but has no rule covering the target path, treat as permitted and continue

---

## Workflow A — type: "recurring"

Use this when the business runs the same events on a repeating schedule (weekly shows, trivia nights, etc.). Each event series has its own MDX file that persists indefinitely; only the `eventDates` array changes.

Config also contains:
- `events` — array of event series, each with:
  - `outputPath` — path to the MDX file to update (relative to project root)
  - `matchHint` — how to identify this series in the crawled page

### A1. Fetch the events page
Use WebFetch on `url` (robots.txt already cleared in Step 2). Look for recurring shows, schedules, or day-of-week patterns.

### A2. Extract dates per series
For each entry in `events`:
- Use `matchHint` to identify matching events on the page
- Extract all upcoming dates (today or later) in YYYY-MM-DD format
- If no explicit dates are listed but a recurring day pattern is shown (e.g. "every Friday"), generate dates for the next 12 weeks from today

### A3. Update the MDX file
- Read the existing file at `outputPath`
- Replace only the `eventDates` array with the new sorted list of future dates
- Preserve every other frontmatter field and all body content exactly as-is
- Write the file back

### A4. Handle eventDatesDetails (if present)
See the **eventDates and eventDatesDetails** section below.

---

## Workflow B — type: "calendar"

Use this when the business posts individual one-off events with their own titles, descriptions, and details. Each event gets its own MDX file, named from the event title.

Config also contains:
- `outputDir` — directory to write event files into (relative to project root)
- `slugPrefix` — prefix for generated filenames (e.g. `"tap-house"` → `tap-house-national-bourbon-day.mdx`)
- `defaultFrontmatter` — frontmatter fields to apply to every generated file (venue, address, tags, iconPath, eventLink, entranceCost, layout)

### B1. Fetch the events page
Use WebFetch on `url`. Extract all upcoming events with their title, date, time, description, and any cost or ticket info.

### B2. For each upcoming event found
- Slugify the event title: lowercase, replace spaces and special characters with hyphens
- Construct the filename: `{slugPrefix}-{slugified-title}.mdx`
- Check if a file already exists at `{outputDir}/{filename}`
  - If it **exists**: skip it — do not overwrite manually curated content
  - If it **does not exist**: create it using the template below

### B3. New file template

**Single-date event** — use `pubDate`:
```mdx
---
title: "{event title}"
published: true
pubDate: "{YYYY-MM-DD}"
time: "{time or omit if unknown}"
entranceCost: "{cost or 'Free' if none listed}"
seoDescription: "{1-2 sentence description of the event}"
venue: {from defaultFrontmatter}
address: {from defaultFrontmatter}
iconPath: {from defaultFrontmatter}
eventLink: {from defaultFrontmatter}
tags: {from defaultFrontmatter}
layout: {from defaultFrontmatter}
---
```

**Multi-date one-off event** — when an event runs on multiple non-consecutive dates (e.g. a market across two separate weekends), use `eventDates` instead of `pubDate`:
```mdx
---
title: "{event title}"
published: true
eventDates:
  - "{YYYY-MM-DD}"
  - "{YYYY-MM-DD}"
time: "{time or omit if unknown}"
entranceCost: "{cost or 'Free' if none listed}"
seoDescription: "{1-2 sentence description of the event}"
venue: {from defaultFrontmatter}
address: {from defaultFrontmatter}
iconPath: {from defaultFrontmatter}
eventLink: {from defaultFrontmatter}
tags: {from defaultFrontmatter}
layout: {from defaultFrontmatter}
---
```

Use `eventDates` any time the event has two or more discrete dates that are not a weekly recurring pattern. Sort dates oldest-first.

If `defaultFrontmatter` contains `spotlight: true`, include it as a frontmatter field:

```mdx
spotlight: true
```

Omit the field entirely when not present — do not write `spotlight: false`.

{body copy — see B3a below}
```

### B3a. Body copy requirement

Body copy must be at least 100 words. It must cover:
- Who the act is and what their sound or style is like — be specific, not generic ("driving post-punk with shouted harmonies" beats "energetic rock music")
- Why this specific show is worth attending: is it a rare tour stop, a local act with a loyal following, a record release, an unusually small venue for this artist?
- Any key logistics worth calling out (sold out, age restriction, early doors, etc.)
- One honest, useful detail a first-timer would want to know — parking, door time vs. show time, standing room only, etc.

Write like you're recommending the show to a friend, not writing a press release. Specific beats general. Honest beats promotional.

If the source page does not provide enough detail, use WebSearch to research the artist or event before writing. Do not publish thin copy — always meet the 100-word floor.

After all files are written, run `python3 expand_events.py` from the project root. This brings every new event file up to 200+ words by appending venue context, genre tips, and practical details from frontmatter. It is fast and non-destructive — it only adds to files that are under 200 words.

---

## How eventDates and eventDatesDetails work together

Every recurring event file uses `eventDates` as the source of truth — a simple array of date strings. This is always the field you update.

`eventDatesDetails` is an optional enrichment layer. Some files also contain an `eventDatesDetails` array where individual dates carry per-date content rendered on the event page:

```yaml
eventDatesDetails:
  - date: "2026-05-10"
    topDetails:
      title: "Market Fresh Idea"
      text: "Use fresh spring vegetables from the market to make a light pasta primavera."
    bottomDetails:
      title: "Visitor Tip"
      text: "Parking fills up by midday — arrive early or take the shuttle."
```

Not every date in `eventDates` needs a corresponding `eventDatesDetails` entry. When a date has no entry, the page renders with just the base event content.

### Handling eventDatesDetails when updating (recurring only)
- If the existing file has no `eventDatesDetails`, do not add one — leave it absent
- If the existing file already has `eventDatesDetails`:
  - **Preserve** all existing entries whose dates are still in the updated `eventDates` array
  - **Remove** entries for dates that are no longer in `eventDates` (past dates being pruned)
  - **Add new entries** for each newly added date — generate `topDetails` and `bottomDetails` that are specific and useful, not generic. `topDetails` should give a concrete reason to attend this date (the act, the theme, what's special). `bottomDetails` should give a real visitor tip for this venue: parking, what time to arrive, what to order, where to stand. Match the tone and style of existing entries.

---

## Event Schema

Event schema (`@type: Event`) fires automatically via `BlogPostLayout.astro` for any file that has `venue` set.

- Single-date events: `pubDate` is used as `startDate`
- Multi-date events: the first entry in `eventDates` is used as `startDate`
- Always include `venue` in every event file — omitting it suppresses the schema entirely

No manual schema markup is needed. Keep `venue` populated and the layout will handle it.

## Writing Rules

Any prose written into MDX files must follow these rules:

- No em-dashes (`—` or `--`)
- No parenthetical asides — use a separate sentence instead
- No hedging phrases ("it's worth noting", "essentially", "arguably", "in many ways")
- No filler openers ("Join us", "Don't miss", "Get ready for")
- Short sentences — 20 words or fewer
- Active voice only

## Rules
- When pruning past dates from an existing file, only remove dates that are more than 30 days before today — keep recent past dates (within 30 days) so they stay visible on the site
- Date format must be YYYY-MM-DD (e.g. `"2026-05-10"`)
- Do not modify title, venue, address, tags, iconPath, time, entranceCost, eventLink, or body content of existing files
- Only modify eventDatesDetails as described above — never rewrite existing entries
- If the website is unreachable or returns no useful data, stop and report the error
- If $ARGUMENTS does not match any file in `.claude/event-sources/`, list the available slugs and stop

### Layout path rule

The correct `layout` value depends on how deep the output file sits under `src/pages/`:

| File location | Correct layout value |
|---|---|
| `src/pages/chattanooga/events/file.mdx` | `"../../../layouts/BlogPostLayout.astro"` |
| `src/pages/chattanooga/events/venue/file.mdx` | `"../../../../layouts/BlogPostLayout.astro"` |
| `src/pages/chattanooga/events/city/X/file.mdx` | `"../../../../../layouts/BlogPostLayout.astro"` |
| `src/pages/chattanooga/events/city/X/venue/file.mdx` | `"../../../../../../layouts/BlogPostLayout.astro"` |

The `defaultFrontmatter.layout` in the config is already set to the correct depth — use it as-is. Never hardcode a fixed number of `../`. If you are unsure, count directory segments between the file and `src/` and use that many `../` before `layouts/BlogPostLayout.astro`.

## Report (both workflows)
After completing, print a summary:
- Business name and type
- Each file created or updated, with date count or action taken
- Any events or series where no data was found (flag for manual review)
