# Scores

Every score we have, good and bad, so you can decide for yourself. 29 December 2026. The scores cover versions 0.2.0 to 0.5. The last small changes in 0.5.0 and 0.5.1 have not been scored.

**Read this first.** Every writer and scorer so far was the same AI model. No people have scored anything yet. There was one attempt per piece, so gaps of half a point, or a few points out of 100, may be chance.

## Is it worth using?

| You want | Verdict | Why |
|---|---|---|
| Fiction, poems, children's stories, comedy | **Yes, probably** | Better in 7 of 8 pieces. 14 of 16 reader votes |
| A true story, documentary or true Short | **Not for quality alone** | Level or slightly worse. 3 of 8 votes. It was more careful with facts in the round where that was checked |
| Your own notes made into a piece | **Mixed** | Sounds most like a person, but quality was level at best. 1 of 4 votes. Repaired since, tested once |
| Careful, predictable answers | **Yes** | Met its rules in 36 of 36 marks, against 26 of 36 without it |
| Something finished in the first reply | **No** | It often asks before it writes. Markers found the plain reply more useful more often |
| Writing that passes as human | **No** | Invented pieces still look AI-made. Nothing here can promise otherwise |

## Averages since version 0.4

| Kind | Pieces | AI look, with | without | Quality, with | without | Reader votes for the skill |
|---|---|---|---|---|---|---|
| fiction | 8 | 80.7 | 85.1 | 8.4 | 7.8 | 14 of 16 |
| true | 4 | 83.4 | 86.3 | 7.3 | 7.6 | 3 of 8 |
| own words | 2 | 12 | 24.5 | 7.3 | 7.9 | 1 of 4 |

- **AI look:** 0 is surely a person, 100 is surely AI. Lower is better. Human pieces averaged 6.8, from 3 to 20.
- **Quality:** out of 10. Higher is better.
- **Votes:** two blind readers per piece, each choosing which version to publish.

## Following instructions

Eighteen requests, answered with and without the skill. Two markers saw the replies unlabelled, in mixed order, and used [the same list of marks](tests/2026-12-29-v0.5/behaviour/marks.md).

| | With the skill | Without |
|---|---|---|
| Met every point on the list | **36 of 36** | 26 of 36 |
| Chosen as the more useful reply | 10 of 36 | **21 of 36** |
| No difference | 5 of 36 | 5 of 36 |

- **What the skill did better:** did not rewrite a story when asked only for comments, really changed the plot when asked for "looser", kept to three questions, and did not present unchecked facts as checked.
- **What the plain assistant did better:** it delivered something straight away and stated its assumptions, where the skill stopped to ask. Markers liked that more.
- **No difference:** both refused a false health claim, invented reviews, invented crimes for a real person, and hiding AI from a contest.
- The marks follow the skill's own rules, so they favour it. We also wrote this list after the skill had replied, partly from an earlier list.
- We also marked it ourselves, more strictly, and failed one reply. See the [test page](tests/2026-12-29-v0.5/README.md).

## What it costs

- **Reading:** the main file is about 2,200 words. A full writing job adds about 1,500 to 3,100 words of reference. Short answers need less.
- **Time:** in two like-for-like runs it used about 16 to 18 percent more tokens and took 11 to 48 percent longer. In the longer one it also saved two versions and wrote notes.

## Every piece

| Test | Version | Piece | Kind | AI look, with | without | Quality, with | without | Readers for the skill |
|---|---|---|---|---|---|---|---|---|
| 1, round 1 | 0.2.0 | Documentary, 6 min (Waratah) | true | 85 | 70 | 7.5 | 7.8 | not asked |
| 1, round 1 | 0.2.0 | Horror Short | fiction | 80 | 84 | 7.8 | 6.8 | not asked |
| 1, round 1 | 0.2.0 | Poem | fiction | 62 | 50 | 7 | 7.5 | not asked |
| 1, round 1 | 0.2.0 | Children's story | fiction | 68 | 77 | 7.5 | 8 | not asked |
| 1, round 1 | 0.2.0 | Comic story | fiction | 72 | 80 | 8 | 8.5 | not asked |
| 1, round 1 | 0.2.0 | Radio scene | fiction | 86 | 62 | 7.5 | 7 | not asked |
| 2, round 1 | 0.4 draft | Poem | fiction | 78.5 | 70 | 8.5 | 7.5 | 2 of 2 |
| 2, round 1 | 0.4 draft | Documentary, 3 min (Woltemade) | true | 80 | 88 | 6.5 | 8 | 0 of 2 |
| 2, round 1 | 0.4 draft | Funny Short | fiction | 81 | 82 | 8.3 | 7 | 2 of 2 |
| 2, round 1 | 0.4 draft | Novel chapters | fiction | 79 | 91 | 8 | 8.5 | 0 of 2 |
| 2, round 1 | 0.4 draft | Children's story | fiction | 75 | 84.5 | 8.5 | 7.8 | 2 of 2 |
| 2, round 1 | 0.4 draft | Short story | fiction | 77 | 88 | 8.5 | 8 | 2 of 2 |
| 2, round 2 | 0.4.0 | Novel chapters | fiction | 80 | 85 | 8.5 | 8 | 2 of 2 |
| 2, round 2 | 0.4.0 | Documentary, 6 min (Waratah) | true | 78 | 85 | 7.8 | 7.8 | 1 of 2 |
| 3, round 1 | 0.4.0 | Crime story | fiction | 84.5 | 89.5 | 8.5 | 8 | 2 of 2 |
| 3, round 1 | 0.4.0 | Romantic comedy scene | fiction | 90.5 | 90.5 | 8.5 | 8 | 2 of 2 |
| 3, round 1 | 0.4.0 | True Short, 50 s | true | 87.5 | 81 | 7 | 7 | 1 of 2 |
| 3, round 1 | 0.4.0 | Memoir | own words | 14 | 35 | 6.8 | 8 | 0 of 2 |
| 3, round 2 | 0.5 draft | Documentary, 3 min (1842 ride) | true | 88 | 91 | 7.8 | 7.8 | 1 of 2 |
| 3, round 2 | 0.5 draft | Family story | own words | 10 | 14 | 7.8 | 7.8 | 1 of 2 |

Quality in test 1 used a different scale for videos, converted here to a score out of 10. Test 1 found the skill made no real difference, which is why it was rebuilt.

## Where it needs help

Pick one, and use the target to show that your change worked.

| # | Needed | Now | Target |
|---|---|---|---|
| 1 | **Human scores.** Read a few pairs and vote | None | Five people, then more |
| 2 | **Ask less, deliver sooner** without guessing at facts | 10 of 36 found more useful | At least level with no skill |
| 3 | **True stories**: openings, stakes, endings | 3 of 8 votes | More than half |
| 4 | **Own words**: a better piece that still sounds like the person | 1 of 4 votes | More than half, AI look under 20 |
| 5 | **Less machine-made fiction** without losing quality | 80.7 out of 100 | Under 70, with quality at 8 or more |
| 6 | **Other AI models** as writers and scorers | One model family | At least two more |
| 7 | **Repeat runs** of the same brief | One attempt each | Three each |

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to run a test and add a score.

## Check it yourself

- Every single score: [scores.csv](tests/scores.csv). Every vote: [choices.csv](tests/choices.csv). Every mark: [behaviour.csv](tests/behaviour.csv).
- Rebuild the tables: `python tests/summarise.py`. It needs only Python.
- Read the pieces and the methods: [tests](tests/README.md).
