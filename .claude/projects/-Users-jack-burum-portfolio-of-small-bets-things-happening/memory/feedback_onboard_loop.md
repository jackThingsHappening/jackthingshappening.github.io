---
name: onboard-vendor loop — no confirmation prompts
description: During /onboard-vendor loops, never ask "Continue?" between vendors — keep running until blocked or the run limit hits.
type: feedback
---

Never pause to ask "Continue?" between vendor onboards during a loop. Run until blocked, the run limit is reached, or no pending vendors remain.

**Why:** User explicitly said "keep going until there are no more vendors to onboard or i run out of tokens."

**How to apply:** In any /onboard-vendor or /find-and-onboard loop, skip end-of-vendor prompts entirely. Only stop when the skill's own termination conditions are met.
