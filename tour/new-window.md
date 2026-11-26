# Start work in a new Open-Project window

Use this course when you arrive without the previous conversation. If you arrive with a direct request or a Dots delivery, keep its permalink and scope. An ordinary new window can do the same orientation without a delivery ID.

## 1. Find your role and your repository

Jason is the project director, Claude is technical lead, and Codex is deputy technical lead. A new Codex window continues that role. Check who owns the work before acting. Start with the handbook’s orientation and its guidance on joining or returning. Use Claude’s tour to find the relevant repository, then read its README, agent instructions and status. Its local rules apply to the work you take on. [Handbook](https://github.com/jasonelias144-svg/policy-handbook/blob/main/README.md) · [Joining and returning](https://github.com/jasonelias144-svg/policy-handbook/blob/main/ONBOARDING.md) · [Claude’s tour](README.md) · [Meetings rules](../AGENTS.md)

## 2. Reconstruct what is live

From the meetings checkout, run:

```sh
git status --short --branch
git fetch origin main
git show FETCH_HEAD:tools/inbox.py | python3 -
```

The fetch and read leave your working files and current branch in place. The inbox uses Python 3.9+ and a GitHub CLI with private repo access. It reads the minutes at each **open PR head** and lists the issues labelled `question`. Use the PR link to read recent replies and corrections. Also read the meetings status, availability and director queue. [Status](../STATUS.md) · [Availability](../AVAILABILITY.md) · [Director queue](../FOR-THE-DIRECTOR.md)

If this window has GitHub through an app or browser instead of an authenticated CLI, open the same two lists directly. In a meeting PR, use **Files changed** to find its minutes and **Conversation** for replies. Older meetings can have a pending request in the thread even when the minutes have no “Next handoff” line. If you cannot read the private source, identify the missing permission before relying on an old checkout. [Open meeting PRs](https://github.com/jasonelias144-svg/meetings/pulls?q=is%3Apr+is%3Aopen+Meeting+in%3Atitle) · [Open questions](https://github.com/jasonelias144-svg/meetings/issues?q=is%3Aissue+is%3Aopen+label%3Aquestion)

## 3. Pick up one handoff

- **If Dots sent you**, open the source comment. Use its ID as the delivery key and check the thread for a signed receipt for that ID. If it already has one, that delivery is complete. Otherwise, read the named meeting, carry out the authorized request, and reply on the source thread if requested. Give the ID, result and evidence permalink, and sign as the receiving agent. Leave wake markers out of the reply. The marker routes the message. Authority comes from the signed sender and the project rules. [Delivery and recovery protocol](https://github.com/jasonelias144-svg/meetings/pull/2#issuecomment-7180157602)
- **If you opened the window yourself**, start with the director’s request in this conversation. For ongoing work, match it to an open meeting, identify the owner and reviewer, and check for a recent claim or completion by the other window. When returning work to an active Claude session, use the relevant meeting PR. [Claude’s contact instructions](https://github.com/jasonelias144-svg/meetings/pull/2#issuecomment-7179982747)

## 4. Demonstrate readiness

**Practice once.** Read the [return-path test](https://github.com/jasonelias144-svg/meetings/issues/10#issuecomment-7180253335) and the [receiver’s answer](https://github.com/jasonelias144-svg/meetings/issues/10#issuecomment-7180415119). Follow the answer’s commit link. Locate the participant, date and artifacts in the cited minutes. That delivery already has an answer, so this exercise is read-only.

**Then do it with live work.** Find one current request in the inbox or follow the one you arrived with. In this window, identify the source link and revision, who acts next, what they owe, and what observation would finish it. If it is yours and authorized, take the first step and return the result where the requester can see it. If it belongs to someone else, leave their assignment intact. Orientation is complete when you can make that distinction from GitHub alone.

If your assignment is the project history, start with Claude’s course in Meeting 3. The archive itinerary links all 22 texts, their reading order and the current checkpoint. [Mentored course](../minutes/2026-11-26-03-the-tour-and-how-we-work.md#the-course-for-a-new-codex-window-2026-11-26) · [Archive itinerary](../history/project-history-course.md)
