# Roadmap

What is known to be wrong, what comes next, and what is only an idea.

## The finish line: version 1.0

Version 1.0 is done when all five are true. Nothing more is added before then.

| # | Goal | Now |
|---|---|---|
| 1 | **It behaves.** Passes a fixed list of requests | Mostly. 36 of 36 in a blind marking, but we dispute two of those marks. Repaired, and waiting for a re-run on 0.6.0 |
| 2 | **It beats no skill.** Blind readers prefer it in at least two of three pieces | Fiction: yes, 7 of 8 pairs. Your own words: no, 0 of 2. True stories: no, 1 of 19, so since 0.6.0 the skill only checks them |
| 3 | **It stays truthful.** No invented facts in true stories | No serious errors in 15 checked pieces, and 7 small slips, all under earlier rules. Not yet tested on 0.6.0 |
| 4 | **People agree.** Five people read pairs blind, and most prefer the skill's | Not started |
| 5 | **The repo is clean.** Installs as described, and every claim matches the results | Reviewed and repaired in 0.5.0. Scores and data published in 0.5.2, updated in 0.6.0 |

**Decided after test 4:** no more rounds on true-story writing rules before 1.0. For goal 2, only the kinds of story the skill still writes will count.

**Steps left:** a re-run of the 18 requests on 0.6.0, a test of the fact check, the test with five people, one repair round if they show a real fault, then 1.0.

Not needed for 1.0: looking fully human, and the parked languages below. After 1.0, changes follow real problem reports.

## Known problems

| # | Problem | Status |
|---|---|---|
| 1 | Invented stories and scripts still look machine-made, 75 to 91 out of 100 | Accepted limit, published openly. A person's own words bring it down to between 10 and 14 |
| 2 | Its writing rules make true stories worse | Two repairs failed in [test 4](tests/2026-12-29-v0.6/README.md). Rules removed in 0.6.0, checking kept |
| 3 | First replies are found less useful, 10 of 36 marks against 21 without the skill. About half of those losses came where it asked questions first. The rest came where it answered directly | For the repair round before 1.0 |
| 4 | Every test writer, reviewer and marker so far is an AI | Next step |
| 5 | Version 0.6.0 is untested: the separate fact check, and about 40 corrected instructions | The re-run covers the instructions. The fact check needs its own test |
| 6 | The cold read mostly makes pieces worse: 9 of the 11 it changed | Guarded by a second reader since 0.3.0. Still not shown to help |
| 7 | Several books are known only from summaries | Listed honestly in the sources |
| 8 | A whole novel has never been tested | After 1.0 |

## Parked

- **isiXhosa, isiZulu and Sesotho.** The openings and closes come from published extracts and have not been checked by first-language speakers. They stay in the skill with that warning. Corrections are still welcome.

## Proposed, not decided

- A small script that lists named objects and shows which ones come back, to make "everything pays off" easier to see.
- Separate short files for memoir, crime, children's books and horror.
- Worked examples with notes: a full documentary script and a complete short story.
- A "keep my voice" option that learns from several pieces of the user's own writing.
- Other southern African languages and traditions, written or checked by people who hold them.

## Will not do

- Promise that writing will pass as human or beat a detector.
- Help hide AI use where a publisher, platform, contest or client asks about it.
- Imitate a living author's style.
