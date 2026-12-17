# Instagram content agent (research → script → video → reply)

A from-scratch build of the 4-stage pipeline from the "$10k/month Instagram content
agent" pitch video, adapted to our own niche: mystery / curiosity "what if"
stick-figure explainers (same engine as `/stick-figure` and `mystery-reel`).

## Pipeline

1. **Research agent.** Reads recent posts from a seed list of niche accounts via
   Composio's `scrapecreators` toolkit (already connected, pay-per-call, no OAuth
   needed on the target accounts):
   - `SCRAPECREATORS_GET_INSTAGRAM_PROFILE` — follower count, verified, post count.
   - `SCRAPECREATORS_LIST_INSTAGRAM_USER_POSTS` / `..._USER_REELS` — recent posts
     with `like_count`, `comment_count`, `ig_play_count`, `caption.text`, `code`.
   - `SCRAPECREATORS_GET_INSTAGRAM_POST` — full detail on one post by URL/shortcode.
   Rank posts by engagement rate, pull the caption/hook text of the top performers.

2. **Script agent.** Extract the *shape* of a winning hook (not the content) and
   write a new, fact-checked script in that shape for our own niche. Reuse the
   `stick-figure` / `mystery-reel` skill's script rules: ~110-120 words, one idea
   per sentence, hedge theories, show it to the user before animating.

3. **Video.** Build with the existing stick-figure engine (`engine/` in this repo).
   1080x1920 already matches Reels/Shorts.

4. **Reply agent.** Official `instagram` Composio toolkit (needs the user's own
   Instagram Business/Creator account connected — not done yet):
   - `INSTAGRAM_POST_IG_COMMENT_REPLIES` — public reply to a comment.
   - `INSTAGRAM_SEND_TEXT_MESSAGE` — DM, but **cannot start a new thread**; only
     works on an existing conversation. See "Known limitation" below.

## Seed accounts (verified real, same niche)

Hand-verified via `SCRAPECREATORS_GET_INSTAGRAM_PROFILE` (~22 candidate handles
tried, most were squatted/unrelated/private/nonexistent — only these three
resolved to real, active, on-niche accounts):

| handle | followers | verified | notes |
|---|---|---|---|
| `zackdfilms` | 11.6M | yes | "How X works" / "What if you..." mechanism hooks |
| `brightside.official` | 1.7M | yes | broader lifestyle/DIY — only loosely on-niche |
| `thebig.whatif` | 13.2k | no | tiny account, huge engagement (1.9M plays on a 13k-follower account) — best hook model |

This list is short of the "10" in the reference video on purpose: we only kept
accounts that were actually verified real and on-niche rather than padding the
list with guesses. Add more by running the same verify-then-pull steps above
with new candidate handles.

## Real hook patterns found (captions pulled 2025-12-17)

- `zackdfilms`: ultra-short curiosity-gap titles, no fluff — "How The Hollow Mask
  Illusion Works", "What If You Wrapped A Rope Around Earth?", "How Piranhas
  Replace Their Teeth" — one emoji, nothing else.
- `thebig.whatif`: direct-address scenario hook + immediate concrete scene +
  ticking-clock stakes + a direct question to the viewer + a small easter-egg
  curiosity hook. Example opening: *"What if you were the President in a nuclear
  emergency? You're giving a speech at a rally when an agent leans in: 'Sir. We
  have to go. Now.' Missiles are coming, and you have under 10 minutes to decide.
  Nobody can overrule you. What would you do?"* — then "Did you spot the duck?"
  as a comment-bait tag.

Takeaway used in the demo script: short punchy hook + a question the audience
can answer in the comments (not just "like if you agree").

## Known limitation (platform, not implementation)

Instagram's real Messaging API **cannot cold-DM someone just because they
commented** — `INSTAGRAM_SEND_TEXT_MESSAGE` only works on an existing
conversation thread. There is no "private reply to a comment" tool in the
Composio `instagram` toolkit. So the reference video's exact "reply agent DMs a
lead magnet to anyone who comments" flow isn't directly buildable as shown.
Closest real substitute: reply **publicly** on the comment with the guide
link/text via `INSTAGRAM_POST_IG_COMMENT_REPLIES`.

## Demo run

`reels/mandela/` — "The Mandela Effect", built end-to-end with this pipeline's
script-agent approach (hook shape borrowed from `thebig.whatif`'s
direct-address + comment-bait pattern, applied to a different, fact-checked
topic). Ends on a direct comment-bait CTA ("what's your Mandela Effect?").

## Still needed from the user

- Instagram Business/Creator account connection (for posting + replies — not
  needed for the research/script/video stages above).
- The actual lead-magnet guide content/link (a placeholder CTA is used until
  then).
- Confirmation of posting cadence once the account is connected.
