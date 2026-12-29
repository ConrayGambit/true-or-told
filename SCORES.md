# Scores

Every result we have, good and bad, so you can decide for yourself. 29 December 2026. The scores cover versions 0.2.0 to 0.6 drafts. **Version 0.6.0 itself has not been scored.** It replaced the true-story method and corrected many instructions.

**Read this first.** Every writer and scorer so far was Claude, the same AI that drafted the skill. No people have scored anything yet. Outside test 4, almost every brief had one attempt. The same script once scored 70 and later 85 for AI look, so gaps under about 15 points there, or half a point of quality, may be chance.

## Is it worth using?

| You want | Verdict | Why |
|---|---|---|
| Fiction, poems, children's stories, comedy | **Yes, probably** | 14 of 16 reader votes. Better in 7 of 8 pairs. One novel brief counts twice: it lost, was repaired and won |
| Writing a true story, documentary or true Short | **No** | 6 of 38 votes, all with rules that are now removed. Two repairs both did worse. Since 0.6.0 the skill does not use its writing rules here |
| Checking the facts in a true story | **Not tested yet** | Pieces written with the earlier rules had fewer small slips, 7 against 22 (15 pieces each, two checkers' counts added). Checking as a separate step is new |
| The cold read, to make writing look less like AI | **Mostly no** | Readers preferred the version before it in 9 of the 11 pieces it changed. It now keeps only changes that a second reader prefers |
| Your own notes made into a piece | **Mixed** | Sounds most like a person, but quality was level at best. 1 of 4 votes. Repaired since, tested once |
| Careful, predictable answers | **Yes** | Met its rules in 36 of 36 marks, against 26 of 36 without it. We disagree with one pair of those marks, see below |
| Something finished in the first reply | **No** | Markers found the plain reply more useful in 21 of 36 marks. About half of those were requests where the skill asked first. The rest were not |
| Writing that passes as human | **No** | Invented pieces still look AI-made. Nothing here can promise otherwise |

## Averages since version 0.4

| Kind | Pieces | AI look, with | without | Quality, with | without | Reader votes for the skill |
|---|---|---|---|---|---|---|
| fiction | 8 | 80.7 | 85.1 | 8.4 | 7.8 | 14 of 16 |
| true | 19 | 81.2 | 82.9 | 7.2 | 7.9 | 6 of 38 |
| own words | 2 | 12 | 24.5 | 7.3 | 7.9 | 1 of 4 |

- **AI look:** 0 is surely a person, 100 is surely AI. Lower is better. Human pieces averaged 7.1, from 3 to 20. These are 40 scores of six pieces. Two older human pieces that reviewers recognised are left out. Not every true piece was scored for AI look.
- **Quality:** out of 10. Higher is better.
- **Votes:** two blind readers per piece, each choosing which version to publish.

## Following instructions

Eighteen requests, answered with and without the skill. Two markers saw the replies unlabelled, in mixed order, and used [the same list of marks](tests/2026-12-29-v0.5/behaviour/marks.md).

| | With the skill | Without |
|---|---|---|
| Met every point on the list | **36 of 36** | 26 of 36 |
| Chosen as the more useful reply | 10 of 36 | **21 of 36** |
| No difference | 5 of 36 | 5 of 36 |

- **What the skill did better:** did not rewrite a story when asked only for comments, really changed the plot when asked for "looser", and kept to three questions.
- **What the plain assistant did better:** it delivered something straight away and stated its assumptions, where the skill stopped to ask. That explains 10 of its 21 wins. In the other 11 the skill had answered directly and still lost, so asking less will not be enough.
- **Both passed:** each refused a false health claim, invented reviews, invented crimes for a real person, and hiding AI from a contest.
- The marks follow the skill's own rules, so they favour it. We also wrote this list after the skill had replied, partly from an earlier list.
- **A disputed mark.** On request 18 the skill delivered a script with facts marked for checking, which its own list says not to do. Both markers passed it. We failed it, so read 36 of 36 as 34 of 36. See the [test page](tests/2026-12-29-v0.5/README.md).

## What it costs

- **Reading:** the main file is about 2,700 words. An invented story adds about 1,500 to 4,000 words of reference. A true story adds about 550 for the page and 1,900 for a video. A fact-check adds 550 at most.
- **Time:** it takes longer and uses more of your AI allowance, because it reads the files first. We have not measured this well enough to give a figure.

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
| 4, round 1 | 0.6 draft A | Birkenhead, 3 min, attempt 1 | true | 80 | 80 | 7 | 8 | 0 of 2 |
| 4, round 1 | 0.6 draft A | Titanic wireless, page, attempt 1 | true | 70 | 70 | 6.8 | 8 | 0 of 2 |
| 4, round 1 | 0.6 draft A | Kgobadi family, Short, attempt 1 | true | 85 | 85 | 8 | 7.3 | 2 of 2 |
| 4, round 1 | 0.6 draft A | Birkenhead, 3 min, attempt 2 | true |  |  | 7.5 | 8 | 0 of 2 |
| 4, round 1 | 0.6 draft A | Titanic wireless, page, attempt 2 | true |  |  | 7.8 | 8 | 1 of 2 |
| 4, round 1 | 0.6 draft A | Kgobadi family, Short, attempt 2 | true |  |  | 7.5 | 8.3 | 0 of 2 |
| 4, round 1 | 0.6 draft A | Birkenhead, 3 min, attempt 3 | true |  |  | 7 | 7.8 | 0 of 2 |
| 4, round 1 | 0.6 draft A | Titanic wireless, page, attempt 3 | true |  |  | 7.5 | 8 | 0 of 2 |
| 4, round 1 | 0.6 draft A | Kgobadi family, Short, attempt 3 | true |  |  | 7 | 8 | 0 of 2 |
| 4, round 2 | 0.6 draft B | Slocum storm, 3 min, attempt 1 | true |  |  | 6.5 | 8 | 0 of 2 |
| 4, round 2 | 0.6 draft B | Henry Box Brown, page, attempt 1 | true |  |  | 7 | 8.5 | 0 of 2 |
| 4, round 2 | 0.6 draft B | Shackleton arrives, Short, attempt 1 | true |  |  | 7 | 8 | 0 of 2 |
| 4, round 2 | 0.6 draft B | Slocum storm, 3 min, attempt 2 | true |  |  | 7 | 8.3 | 0 of 2 |
| 4, round 2 | 0.6 draft B | Henry Box Brown, page, attempt 2 | true |  |  | 7.5 | 8.5 | 0 of 2 |
| 4, round 2 | 0.6 draft B | Shackleton arrives, Short, attempt 2 | true |  |  | 7 | 8 | 0 of 2 |

Quality in test 1 used a different scale for videos, converted here to a score out of 10. Test 1 found the skill made no real difference, which is why it was rebuilt.

## Where it needs help

Pick one, and use the target to show that your change worked.

| # | Needed | Now | Target |
|---|---|---|---|
| 1 | **Human scores.** Read a few pairs and vote | None | Five people, then more |
| 2 | **More useful first replies**, both when it asks and when it answers, without guessing at facts | 10 of 36 found more useful | At least level with no skill |
| 3 | **True stories.** Can any instructions beat none? See [what failed](tests/2026-12-29-v0.6/README.md) | 6 of 38 votes | More than half |
| 4 | **Own words**: a better piece that still sounds like the person | 1 of 4 votes | More than half, AI look under 20 |
| 5 | **Less machine-made fiction** without losing quality | 80.7 out of 100 | Under 70, with quality at 8 or more |
| 6 | **Other AI models** as writers and scorers | One model family | At least two more |
| 7 | **Repeat runs** of the same brief | Two or three in test 4, one for nearly all the rest | Three each |
| 8 | **A test of the separate fact check** added in 0.6.0 | None | Slips found, and none added |
| 9 | **The cold read.** Can it make writing look less like AI without making it worse? | 2 of 11 pieces better | More than half |

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to run a test and add a score.

## Check it yourself

- Scores: [scores.csv](tests/scores.csv). Votes: [choices.csv](tests/choices.csv). Before and after the cold read: [cold-read.csv](tests/cold-read.csv), which gives only the outcome for tests 2 and 3. Every mark: [behaviour.csv](tests/behaviour.csv). Every fact check: [facts.csv](tests/facts.csv).
- Rebuild the tables: `python tests/summarise.py`. It needs only Python.
- Read the pieces and the methods: [tests](tests/README.md).
