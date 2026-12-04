# Things Happening — Claude Notes

## MDX HTML Rules

MDX is strict about HTML tag matching. Every edit that touches HTML in an MDX file must leave all tags balanced.

- When removing a block (e.g. a `<div class="pb-5">...</div>`), always remove both the opening AND closing tag together
- When adding new HTML, count opens and closes before writing
- Never remove just the inner content of a div and leave the shell — either keep the whole block or delete the whole block
- After any edit to an MDX file that touches HTML structure, mentally trace the open/close nesting before saving

Failure to do this causes MDX parse errors that break the entire page and require manual fixing.

## Research — Blocked Domains

These sites are competitors. Never fetch or cite them in research:

- `noogatoday.com` / `6amcity.com` (redirects there)
- `visitchattanooga.com`

When using WebSearch, always pass these as `blocked_domains`. If a search result only has sources from these domains, search again with different terms or note that no independent source was found.

## Writing Style — Simplified Technical English

All content written for this site must follow Simplified Technical English (STE) principles:

- Short sentences — 20 words or fewer
- Active voice only
- One idea per sentence
- One word, one meaning — do not use the same word to mean two different things
- No noun stacks (e.g. "event registration confirmation page" → "the page that confirms your registration")
- Simple, common words — if a simpler word exists, use it
- No filler phrases ("in order to", "it is important to note that", "please be aware")

This applies to guide copy, event descriptions, editorials, and any prose written into MDX files.

## UI Style Rules

No grey fonts or borders. Use black, white, or site colors (customGreen1, logoDarkGreen) instead.

## Canonical Site URLs

Always verify URLs against the actual file structure before writing them into emails, logs, or content. Do not guess.

Key pages:
- Events calendar: `thingshappening.com/chattanooga/events/`
- Guides index: `thingshappening.com/chattanooga/guides/`

Guides:
- Outdoors: `thingshappening.com/chattanooga/guides/outdoors/`
- Only in Chattanooga: `thingshappening.com/chattanooga/guides/only-in-chattanooga/`
- Cloudland Canyon: `thingshappening.com/chattanooga/guides/cloudland-canyon/`
- North Shore: `thingshappening.com/chattanooga/guides/north-shore/`
- Breweries & Wineries: `thingshappening.com/chattanooga/guides/breweries-and-wineries/`
- Restaurants with a View: `thingshappening.com/chattanooga/guides/restaurants-with-a-view/`
- Desserts & Sweet Treats: `thingshappening.com/chattanooga/guides/confections/`
- Coffee Shops: `thingshappening.com/chattanooga/guides/coffeeshops/`
- Live Music: `thingshappening.com/chattanooga/guides/live-music/`
- Live Sports: `thingshappening.com/chattanooga/guides/live-sports/`
- Performing Arts: `thingshappening.com/chattanooga/guides/performance-arts/`
- Museums & Exhibits: `thingshappening.com/chattanooga/guides/exhibits/`
- Guided Tours: `thingshappening.com/chattanooga/guides/tours/`
- Weekend Hosting (Choo Choo Edition): `thingshappening.com/chattanooga/guides/weekend-hosting-chattanooga-choo-choo-edition/`
- St. Elmo & Lookout Mountain: `thingshappening.com/chattanooga/guides/lookout-st-elmo/`

## Token Efficiency

When processing multiple MDX files in a batch, do not use Read+Edit per file — that doubles tool calls and burns tokens fast. Use a single Bash script with python3 to read and write all files in one pass. Reserve Read+Edit for single-file runs where precision matters.
