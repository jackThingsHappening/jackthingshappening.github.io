---
name: guide-update
description: Review the accumulated research list and apply worthwhile additions and optimizations to a guide
argument-hint: <guide-slug>
---

You are running Step 2 of the guide update pipeline for the ThingsHappening Astro site.

## Goal
Compare the accumulated research against the current guide, add items worth including, and optimize 7 existing content items.

## Step 1 — Load context

Read `.claude/guide-sources.json`. Find the entry for `$ARGUMENTS`.

Read:
- The full research file at `.claude/guide-updates/$ARGUMENTS/` (read ALL dated entries, not just the latest — this is the accumulating list)
- The full guide at the `path` field

## Step 2 — Identify gaps

Compare the research list against the guide's existing content items. For each research finding, decide:
- **Already covered** — skip
- **Worth adding** — flag it

Criteria for "worth adding":
- It's a real, verifiable place or experience
- It fits the guide's existing tone and scope
- It adds genuine value a reader would appreciate
- It's not a duplicate of something already there under a different name
- **It adds an angle not already covered by any standard Chattanooga guide** — prioritize insider tips, specific recommendations, honest assessments, and anything that makes this guide feel written by someone who actually lives here

Prefer Pass B findings (insider angles) from the research file over Pass A findings when both qualify.

Add **up to 3 new items** per run. Quality over quantity.

## Step 3 — Add new content items and vendor links

**MDX tilde rule:** Never write `~` bare inside MDX HTML blocks. The MDX parser treats `~` as a strikethrough delimiter — two tildes in the same block become a strikethrough span that can swallow `</div>` tags and break the build. Use `&#126;` instead (e.g., `&#126;$49` not `~$49`). This applies to price approximations, ranges, and any other use of tilde.

For each item being added, insert it as a new numbered content block in the appropriate section of the guide. Follow the exact HTML structure used by existing items:

```html
<div class="pb-10">
  <div class="text-3xl pb-2">
    <span class="color-pink mr-2"><b>N.</b></span>
    Place or Experience Name
  </div>
  <div>
    2-3 sentence description in the guide's casual, local voice. Include a link if there's a reliable website. Concrete details over marketing language.
  </div>
</div>
```

Update the numbering of subsequent items if inserting mid-section.

**Vendor event link:** For each new item added, check whether the venue has an events page at `/chattanooga/events/[vendor-slug]/`. Run `ls src/pages/chattanooga/events/` to see available vendor directories. If a match exists, include `{text: "Upcoming Events", link: "/chattanooga/events/[slug]/"}` in the item's `links` array in frontmatter. Do not use `target: "_blank"` on this link — it is internal.

Update the `lastUpdated` frontmatter field to today's date in MM/DD/YYYY format. This must happen even if only existing items were optimized — any run that touches the guide should update this field.

## Step 4 — Review 7 existing content items

Pick 7 existing content items from the guide. Prioritize items that haven't been recently updated, reference potentially stale dates/prices/URLs, or have descriptions that feel generic. For each:
- Verify the business still exists (use WebFetch on their website or a search)
- Check for outdated facts (old hours, closed locations, dead links, stale prices)
- Upgrade the description quality: push toward concrete specifics (a dish to order, a time to visit, what to skip), honest assessments, and local voice — not just accuracy fixes
- Update any dead links

Make edits in place. Fix what's wrong. Also improve descriptions that are technically accurate but generic — vague praise ("great food," "beautiful views") should become specific detail.

## Step 5 — Report

Print:
- Items added (name + section)
- Items reviewed, with any changes made
- Items skipped and why
