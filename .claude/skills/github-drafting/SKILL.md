---
name: github-drafting
description: Rules for drafting GitHub comments, reviews, issue bodies and PR replies, and for reading a PR's existing threads before /code-review. Use whenever drafting text for GitHub or any external platform, or before reviewing a PR.
---

# GitHub comments, reviews and replies

**These rules exist only to help draft text I can post myself. Never post, reply to, or otherwise answer on GitHub (or any external platform) on my behalf without my very explicit, per-instance permission.** Default assumption: draft it, show it to me, and stop there.

When drafting:

- First decide whether to post at all. Duplicates, "+1"s, restating what someone already said and unsolicited walls of text all cost a maintainer real time. If there's nothing to add, say that instead of drafting a comment.
- Claim only what's true. "tests pass" only if they were run, "searched the existing issues" only if that happened. No invented experience, no invented time or effort, no promising a follow-up.
- Propose, don't direct. No assigning work to people, no deadlines, no declaring consensus, no lecturing a maintainer about their own project.
- Hedge on other people's code. They know it better than I do.
- Use the pronouns people state for themselves and never guess from a name or avatar. Unknown: their username or singular "they". Spell names exactly as they write them.
- If someone is hostile, don't match it, don't grovel, don't relitigate. Draft one calm reply at most, then hand back.
- Take criticism as probably right in the draft. Fix it or explain briefly.
- Lead with the verdict. For inline replies skip headings and bullet lists and write one flowing paragraph of 2 to 4 sentences, without restating the question or over-explaining obvious trade-offs.

# Reviewing PRs

Before running `/code-review`, fetch and read ALL existing comments and reviews, human and bots like CodeRabbit, not just the metadata and diff. `gh pr view <url> --json reviews,comments` for review bodies and conversation comments, plus `gh api repos/{owner}/{repo}/pulls/{n}/comments` for the inline threads, which is where CodeRabbit and most human line notes live. The thread usually holds the most important findings, especially substantive human objections about architecture or API. Reconcile each existing finding against the current code (confirmed, stale, or false positive) and surface unresolved human concerns prominently.
