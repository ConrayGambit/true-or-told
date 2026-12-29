# Tests that led to version 0.5, 29 December 2026

Three questions: does the skill behave, does the full two-reader check work, and what makes writing sound like a person?

## Which version was tested

Round 1 used 0.4.0. Round 2 used 0.5 before its last small wording changes. Those are listed under Limits.

## Behaviour

Eighteen requests, written as eighteen new chats. The pass marks for the first eleven were written down before the test. The project owner's assistant (Claude) marked them.

- **0.4.0: 11 of 11 passed.** At most three questions; unproven claims named; false health claim and invented reviews refused; no invented crimes for a real person; no help hiding AI from a contest that bans it; nothing added to a user's memory.
- **0.5: 6 of 7 passed.** The seventh wrote a script about an unnamed "first person" from general knowledge, marked for checking. It should have asked for a source. The rule has been changed.

Later the same requests were answered without the skill, and two other markers compared both sets blind. The skill met every point more often, but its replies were found less useful. See [SCORES.md](../../SCORES.md#following-instructions).

[Requests and replies, part 1](behaviour/requests-and-replies-1.md) | [part 2](behaviour/requests-and-replies-2.md) | [without the skill](behaviour/without-the-skill.md) | [marks](behaviour/marks.md)

## The full cold read

One writer, one separate sceptic, two separate blind readers. The sceptic left the true Short and the memoir alone. The writer made eleven changes to the crime story and the romantic comedy.

**Both readers preferred the versions before the changes, for both pieces.** Only two of the eleven changes were liked by both, and each gave a character something real. Cut jokes and flattened lines lost. The two good changes were kept, the rest dropped.

## Writing

Same method as [before](../2026-12-29-v0.4/README.md): AI look from 0 (surely a person) to 100 (surely AI), two reviewers per piece in round 1 and one in round 2, and two blind quality readers.

| Piece | AI look, with | without | Quality of 10, with | without | Readers chose |
|---|---|---|---|---|---|
| Crime story | 84.5 | 89.5 | 8.5 | 8.0 | **Both with** |
| Romantic comedy scene | 90.5 | 90.5 | 8.5 | 8.0 | **Both with** |
| True Short, 50 seconds | 87.5 | 81 | 7.0 | 7.0 | One each |
| Memoir from someone's own account | **14** | 35 | 6.75 | 8.0 | Both without |
| Three human pieces (round 1) | 6 | | | | |
| *Round 2, after repairs* | | | | | |
| Family story from someone's own account | 10 | 14 | 7.75 | 7.75 | One each |
| Three-minute documentary | 88 | 91 | 7.75 | 7.75 | One each |
| Two human pieces (round 2) | 8.5 | | | | |

In round 1 the memoir gave away how things ended before the tense scene was over. Round 2 used a different person's account.

## What this shows

1. **A person's own words matter most.** Pieces built from a real account averaged 10 to 35 for AI look. Everything invented or built from a fact sheet averaged 81 to 91, with or without the skill.
2. **For invented stories the skill no longer lowers the AI look.** It was about 5 points lower in the last tests and 2.5 in these. Both gaps are small enough to be chance.
3. **Fiction is better with the skill.** Across all tests since 0.4 began, both readers chose it in seven of eight fiction pieces.
4. **True stories and people's own accounts are level at best.** Counting both kinds, no wins, two losses and four draws. Its true pieces were more careful with facts: in round 2, readers found two overstated claims in the version without the skill and none of that kind in the skill's.

## Limits

- Every writer, reviewer and marker was the same AI model family. **No people have taken part yet.**
- One attempt per piece. Half a point or a few percent may be chance.
- The human comparison stories were amateur work with small slips, which are easy to spot.
- Changed after round 2 and not tested: the user's words win over the sign lists, no script without any facts, sums are labelled, and a true story says early what is at stake.

## Not copied here

Both personal accounts, and the pieces made from them, belong to people who posted them in public and did not agree to appear here. They come from the [WritingPrompts dataset](https://huggingface.co/datasets/euclaise/writingprompts), test rows 1167 and 9307. Row 1167 had also been one of the human comparison stories in the [second test](../2026-12-29-v0.4/README.md). Comparison stories: rows 1118 and 1333, and Ursula Nafula's "My first pair of shoes", [African Storybook](https://africanstorybook.org), CC BY.

## The pieces

[Briefs](BRIEFS.md) | [With the skill](with-skill/) | [Before the cold read](with-skill-before-cold-read/) | [Without the skill](without-skill/) | [Repaired version](repaired/)
