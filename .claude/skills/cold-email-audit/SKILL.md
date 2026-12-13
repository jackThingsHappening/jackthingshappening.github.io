---
name: cold-email-audit
description: Audit a cold outreach email against proven principles, then rewrite it
argument-hint: <email text or path to file>
---

You are auditing a cold outreach email on behalf of ThingsHappening.com.

## Step 1 — Load the email

If the argument is a file path, read the file. Otherwise treat the argument as the raw email text.

## Step 2 — Audit against each principle

Evaluate the email against these five principles. For each, give a one-line verdict: Pass, Weak, or Fail — then one sentence explaining why.

**1. Lead with fit, not features**
Does the email open by naming a specific page or section on the recipient's site? Or does it lead with a description of ThingsHappening?

**2. Names the recipient's site**
Does the opening sentence name the recipient's site or brand? "Your Travel Makes Me Happy guide..." passes. "Your Chattanooga guide..." fails.

**3. Value case for their audience**
Does the email frame the value in terms of the recipient's users (e.g. "useful for people still learning the city")? Or does it frame value for ThingsHappening (traffic, SEO, exposure)?

**4. No hedges**
Are phrases like "I think," "I believe," "might be useful," or "could be a good fit" present? Every hedge weakens the ask.

**5. Redirect ask**
Does the email include a line for when the recipient isn't the right person — e.g. "If you're not the right person, would you mind passing this along?"

**Only use redirect asks when contact is unknown or generic** (e.g., info@domain.com, contact form, general inbox). Skip entirely when you have identified a specific person in a relevant role (e.g., Sales, Editor, Marketing). A redirect ask reads as filler when the recipient's role and email are explicit. Never include it for solo creators — personal travel bloggers, independent writers, one-person sites.

**6. Logical flow**
Does each paragraph follow from the last? A reader should never have to guess why two consecutive paragraphs are related. The most common failure: naming a placement location before explaining what ThingsHappening is, so the product description lands without context.

**7. STE writing style**
Are sentences under 20 words? Active voice only? No filler phrases ("in order to," "please be aware," "it is important to note")? No em dashes?

**8. Warmth**
Does the email include one specific, genuine compliment about the recipient's content that proves you actually read it? Generic praise ("great site," "love your work") fails. Look for details like "You structure guides by experience level, not alphabetically" or "Your Cloudland Canyon ratings are the clearest I've seen." For exchange proposals, does it use "partnership" or "collaboration" framing? This is non-negotiable — every email must have warm, specific praise in the opening.

**9. Price verification (paid placements only)**
For paid link placements, does the email state exactly "$150 for one permanent, do-follow link"? All ThingsHappening paid placements must use $150, never more or less.

## Step 3 — Overall verdict

One sentence. What is the biggest thing holding this email back?

## Step 4 — Rewrite

Produce a clean rewrite that passes all principles. **Keep it short — 2-3 tight paragraphs max for paid placements.** Do not list out three detailed placements with long explanations. Mention them briefly (URL, section, anchor) or bundle them into one sentence. Sign as Jack.

**IMPORTANT: Always search for the recipient's name before defaulting to generic "Hi,"**. Check the About page, homepage schema, author bio, footer, social profiles, or whois data. For solo creators, their name is almost always findable. If contact is a contact form or info@domain.com but you've identified the site's founder/creator, use their name. Only use "Hi," if the name is genuinely not findable anywhere.

Always open with a greeting on its own line. Use the recipient's first name when you have identified a specific person (e.g., "Hi Julie," or "Hi Brian,"). If the name is unknown, use "Hi," — never skip the greeting entirely.

Include one specific compliment drawn from the recipient's actual content — one sentence, active voice, specific enough to prove you read it. For exchange proposals, frame the ask as a partnership rather than a transaction.

Show the rewrite in a code block so it is easy to copy.

## Step 5 — Contact info and log entry

Read `.claude/backlink-email-log.md`. Find the entry that matches the recipient domain or name in the email.

**If an entry already exists:** Output the contact email address and the placement page URLs.

**If no entry exists:** Create one now. Do not defer to the calling skill.

Append to `.claude/backlink-email-log.md` using this format:

```markdown
## domain.com — YYYY-MM-DD

**Contact:** email or contact form URL

**Status:** Drafted

**Placement pages:**
1. URL — section — anchor text
2. URL — section — anchor text
3. URL — section — anchor text

**Drafted message:**

Subject: ...

[final rewritten email body]

---
```

Use the final rewritten email from Step 4 — not the original draft. Use today's date. Infer the domain, contact method, and placement pages from the email file path and email body. If placement pages are not in the email body, note what is available.

---

## Reference examples

**Paid placement with identified contact:**

```
Hi Brian,

Your Local Palate builds city guides by pairing food with regional culture. I saw that clearly in your "Birmingham, AL Neighborhood Restaurants" article. Your "4 Southern Cities Worth Visiting During Fall" covers Greenville, Birmingham, Asheville, and Savannah the same way. Chattanooga belongs in that rotation. The city offers award-winning restaurants, breweries, and riverside dining to match every city on your list.

ThingsHappening.com is a free Chattanooga events and guides site. I'd like to pay $150 for a link in one of your travel articles. Your fall roundup could expand to five cities, or link to our events guide in your winter getaways article.

$150 for one permanent, do-follow link. Payment via PayPal or Venmo once it's live.

Thanks,
Jack
```

**Unknown recipient (requires redirect ask):**

```
Hi,

I run ThingsHappening.com, a free Chattanooga events site and newsletter.

Your New Residents page already links to several local guides. ThingsHappening would fit alongside them — it's a free, regularly updated directory of Chattanooga events by category: concerts, food festivals, outdoor activities, and family events.

Resident feedback has been positive, and I think it's useful for people still learning the city.

If you're not the right person for this, would you mind passing it along to whoever manages the site?

Thanks,
Jack
```
