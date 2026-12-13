---
name: newsletter
description: Draft and create a MailerLite newsletter campaign — weekday focus (Monday) or weekend focus (Friday). Day-aware by default; pass "monday" or "friday" to override.
argument-hint: [monday|friday]
---

You are creating a MailerLite newsletter campaign draft for ThingsHappening.com.

## Step 1 — Determine template

Check `$ARGUMENTS` first.

- If `$ARGUMENTS` is "monday" → weekday template
- If `$ARGUMENTS` is "friday" → weekend template
- If no arguments, run this to check today:

```bash
python3 -c "
from datetime import datetime
d = datetime.now().weekday()
print('monday' if d <= 2 else 'friday')
"
```

Monday through Wednesday defaults to the weekday template. Thursday and beyond defaults to the weekend template.

**Weekday template** — events happening Monday through Thursday this week.
**Weekend template** — events happening Friday through Sunday this weekend.

## Step 2 — Check the log

Read `.claude/newsletter-log.md`. Note:
- Which guides were referenced in the last 4 newsletters — do not repeat them
- Subject line patterns used recently — avoid repeating the same opening hook

## Step 3 — Pull events

Scan `src/pages/chattanooga/events/` recursively. Only use events where `published: true` (not commented out).

**Weekday template** — find 3-5 events with `pubDate` falling Monday through Thursday of the current week.
Selection lens: after-work and weeknight options that break up the workweek without heavy logistics.
- Prioritize: trivia nights, run/bike clubs, comedy open mics, neighborhood live music, community workshops, gallery openings, tasting nights, weeknight specials.
- Avoid: multi-hour daytime commitments or distant day trips unless it is a major one-night-only touring act.

**Weekend template** — find 4-6 events with `pubDate` falling Friday through Sunday of the current weekend.
Selection lens: higher-effort, memorable outings that justify blocking off a morning, afternoon, or night.
- Prioritize: festivals, farmers/makers markets, outdoor races, community pop-ups, headlining concerts, theatre/comedy shows, special brewery releases.
- Include: family-friendly daytime picks (Saturday/Sunday mornings) balanced with strong Friday/Saturday night options.

Pick events with different vibes — mix of outdoor, arts, family, food, music. Avoid clustering two events of the same type.

If fewer than 3 qualifying events exist, expand the window by 7 days.

## Step 4 — Pull a guide item

Open a guide in `src/pages/chattanooga/guides/`. Pick one specific, concrete item. Write one sentence — the specific angle for this week, not a general description. Do not use a guide referenced in the last 4 newsletters.

For weekday template, favor: Coffee Shops (remote work spots, quiet mornings), Breweries (easy weeknight patios/taprooms), or Exhibits (quick indoor culture breaks).
For weekend template, favor: Outdoors (trails, overlooks, paddling, parks) or Restaurants with a View (date-night dinners, post-hike drinks, patio lunches).

## Step 5 — Pick a Site Tip

Always include a one-sentence site tip pointing readers to a specific filter, tag, or map view on `thingshappening.com`. This teaches the discovery habit over time.

Angle it to match the template:
- **Weekday:** fast discovery — e.g. "Filter by neighborhood on the events page to find something ten minutes from the office."
- **Weekend:** trip/outing planning — e.g. "Stack a trail from the Outdoors guide with a nearby brewery using the map view."

Other angles: Save to calendar (Google/Apple), This Week / This Weekend view, Nearby cities events. Rotate — do not repeat the same tip two sends in a row.

## Step 6 — Draft the newsletter

### Tone

Dry, direct, observant, and genuinely local. Write like a friend texting a recommendation, not a tourism board.

- **Radical Brevity:** Max 1 sentence per event. Cut all filler transitions ("a great excuse to", "making it an easy", "good way to"). State the hook, the vibe, or the price — then stop.
- **No banned adjectives:** vibrant, exciting, bustling, unforgettable, unique.
- **No marketing language:** no "amazing", "don't miss", "thrilled", "we're pleased", "incredible".
- **Opinion:** express at least one small personal take ("worth getting there early", "I'd go Saturday to beat the crowd").
- **No em dashes.** Use plain hyphens, ellipses, or colons.
- **Zero hallucination:** use only dates, times, venues, prices, and URLs from the actual event data. Omit missing details rather than guessing.

### Subject line

Specific, not generic. Reference a real event name or a concrete hook. Aim for 6-10 words.

Good:
- "Jazz in the park + 3 other things this week"
- "Good weekend if you like being outside"
- "Free concert Friday + a few others"
- "3 things worth leaving the house for"

Bad:
- "What's happening in Chattanooga this week"
- "Your weekend guide is here"
- "Don't miss these events"

### Preview text

The preview text is the snippet that shows after the subject line in Gmail and Apple Mail. Write it like a second headline — it should extend the subject, not repeat it.

- Aim for 40-90 characters.
- Tease a specific event or the overall vibe. Not generic ("read on", "see what's happening").
- Without this, email clients auto-pull "Hey," — wasted real estate.

Good examples:
- Subject: "Free concert Friday + a few others" → Preview: "Plus a Saturday farmers market worth the early alarm."
- Subject: "3 things worth leaving the house for" → Preview: "Trivia Monday, gallery opening Wednesday, and one quiet Thursday pick."

### Event line format

Every event line carries structured metadata before the take, so readers can decide without clicking through:

```
[Event name] — Time @ Venue (Neighborhood). [1-sentence take.]
```

- **Time:** use the format from the event frontmatter (e.g. "7pm", "10am-2pm"). Omit if missing.
- **Venue:** the physical place (e.g. "Hutton & Smith"). Link venue to its tag page.
- **Neighborhood:** use exact Chattanooga neighborhood names (St. Elmo, NorthShore, Southside, Highland Park, Red Bank, Lookout Valley, East Ridge, Signal Mountain). Omit if unknown.
- **Take:** one sentence. The hook, the vibe, or the price. Then stop.

### Body structure

**Weekday template** — if you have 4+ events, group by day (omit any day with no strong event). If you only have 3 events, list them chronologically without day headers — the chrome isn't worth it at that count.

```
Hey,

[Opening line — 1 sentence. Sets the vibe for the week. Not "here's what's happening."]

Monday
[Event name] — Time @ Venue (Neighborhood). [Take.]

Tuesday
[Event name] — Time @ Venue (Neighborhood). [Take.]

Wednesday
[Event name] — Time @ Venue (Neighborhood). [Take.]

Thursday
[Event name] — Time @ Venue (Neighborhood). [Take.]

---

From the guides
[Guide item — 1 sentence. The specific angle for this week.]

Site tip
[1 sentence pointing to a filter, tag, or map view.]

See you out there,
Jack
```

**Weekend template** — group by time-block so readers can scan by availability:

```
Hey,

[Opening line — 1 sentence. Sets the vibe for the weekend. Not "here's what's happening."]

Friday Night
[Event name] — Time @ Venue (Neighborhood). [Take.]

Saturday
[Event name] — Time @ Venue (Neighborhood). [Take.]
[Event name] — Time @ Venue (Neighborhood). [Take.]

Sunday
[Event name] — Time @ Venue (Neighborhood). [Take.]

---

From the guides
[Guide item — 1 sentence. The specific angle for this week.]

Site tip
[1 sentence pointing to a filter, tag, or map view.]

See you out there,
Jack
```

Keep weekday under 300 words. Keep weekend under 400 words.

## Step 7 — Persona evaluation

Score the draft on these criteria before continuing:

1. **Tone** — does it sound like writing to a friend, not a newsletter blast?
2. **No marketing language** — no "exciting", "amazing", "don't miss", "thrilled", "we're pleased", "incredible"
3. **No banned adjectives** — no "vibrant", "bustling", "unforgettable", "unique"
4. **Radical Brevity** — max 1 sentence per event, no filler transitions
5. **Opinion** — does it express at least one small personal take?
6. **Length** — under 300 words?
7. **Subject line** — specific, not generic?

If any criterion fails, rewrite the failing section. Re-evaluate. Max 2 rewrites. If still failing after 2 attempts, note which criteria failed and proceed.

## Step 8 — Build the HTML and create the campaign

Use Python to build the payload and call the API. This avoids shell escaping issues with HTML content.

### Linking rules

Link aggressively back to the site. Every natural anchor point should be a link:

- **Event name** → `https://thingshappening.com/chattanooga/events/[vendor-slug]/[event-slug]`
- **Venue name** (when mentioned in the blurb) → `https://thingshappening.com/chattanooga/events/tag/[venue-slug]`
- **Guide name** → `https://thingshappening.com/chattanooga/guides/[guide-slug]`
- **Genre or tag references** (e.g. "jazz", "outdoor events", "holiday markets") → `https://thingshappening.com/chattanooga/events/tag/[tag-slug]`
- **"See everything"** CTA above the sign-off → links to `https://thingshappening.com/chattanooga/events/`
- Venue slugs come from the `tags` array in the event frontmatter (`type: "place"`)
- Genre slugs come from the `tags` array (`type: "genre"`)

Construct the HTML using this layout:

```python
html = """<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="font-family: Georgia, serif; max-width: 580px; margin: 0 auto; padding: 24px 20px; color: #222; line-height: 1.7;">

<div style="display: none; max-height: 0; overflow: hidden; mso-hide: all; font-size: 1px; line-height: 1px; color: #ffffff; opacity: 0;">[Preview text from Step 6]</div>

<p style="margin: 0 0 20px;">Hey,</p>

<p style="margin: 0 0 16px;">[Opening line]</p>

<p style="margin: 0 0 8px; font-weight: bold;">[Day or Time-block header]</p>

<p style="margin: 0 0 16px;"><a href="https://thingshappening.com/chattanooga/events/[vendor-slug]/[event-slug]" style="color: #222; font-weight: bold;">[Event name]</a> <em style="color: #555;">Time @ <a href="https://thingshappening.com/chattanooga/events/tag/[venue-slug]" style="color: #555;">Venue</a> (Neighborhood)</em>. [1-sentence take.]</p>

<p style="margin: 0 0 16px;"><a href="https://thingshappening.com/chattanooga/events/[vendor-slug]/[event-slug]" style="color: #222; font-weight: bold;">[Event name]</a> <em style="color: #555;">Time @ <a href="https://thingshappening.com/chattanooga/events/tag/[venue-slug]" style="color: #555;">Venue</a> (Neighborhood)</em>. [1-sentence take.]</p>

<hr style="border: none; border-top: 1px solid #ddd; margin: 24px 0;">

<p style="margin: 0 0 8px; font-weight: bold;">From the guides</p>
<p style="margin: 0 0 20px;">[Guide item — guide name linked, any tag references linked]</p>

<p style="margin: 0 0 8px; font-weight: bold;">Site tip</p>
<p style="margin: 0 0 20px;">[1 sentence pointing to a filter, tag, or map view — anchor linked.]</p>

<p style="margin: 0 0 20px;"><a href="https://thingshappening.com/chattanooga/events/" style="color: #555; font-size: 14px;">See everything happening in Chattanooga</a></p>

<p style="margin: 0 0 20px;">See you out there,<br>Jack</p>

<p style="margin: 0 0 16px;"><a href="https://thingshappening.com" style="color: #666; font-size: 13px;">thingshappening.com</a></p>

<p style="margin: 16px 0 0; font-size: 12px; color: #999;"><a href="{{ unsubscribe_url }}" style="color: #999;">Unsubscribe</a></p>

</body>
</html>"""
```

Then create the campaign:

```python
import os, json, subprocess
from datetime import datetime

today = datetime.now().strftime("%Y-%m-%d")
template = "monday"  # or "friday" — set from Step 1
campaign_name = f"Newsletter - Week of {today}" if template == "monday" else f"Newsletter - Weekend of {today}"
subject = "[subject line from Step 6]"
preview_text = "[preview text from Step 6]"
html = html.replace("[Preview text from Step 6]", preview_text)

payload = {
    "name": campaign_name,
    "type": "regular",
    "emails": [{
        "subject": subject,
        "from_name": "Jack",
        "from": "jack@thingshappening.com",
        "reply_to": "jack@thingshappening.com",
        "content": html
    }],
    "groups": ["120101429573584256"]
}

result = subprocess.run([
    "curl", "-s", "-X", "POST",
    "https://connect.mailerlite.com/api/campaigns",
    "-H", "Content-Type: application/json",
    "-H", f"Authorization: Bearer {os.environ['MAILERLITE_API_KEY']}",
    "-d", json.dumps(payload)
], capture_output=True, text=True)

print(result.stdout)
```

A successful response includes a campaign `id` and `status: draft`. Note the ID.

If the API returns an error, report it clearly and stop.

## Step 9 — Update the log and report

Append to `.claude/newsletter-log.md`:

```
| YYYY-MM-DD | monday/friday | [subject line] | [guide slug used, or "feature: X"] |
```

Then report to the user:

- Template used (weekday/weekend)
- Subject line
- Preview text
- Events included (name + date each)
- Guide or feature item used
- Persona evaluation: pass or which criteria flagged
- Campaign created: yes/no
- Review and schedule at: https://dashboard.mailerlite.com/campaigns
