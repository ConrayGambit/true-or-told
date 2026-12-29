# Tests that led to version 0.4, 29 December 2026

The [first test](../2026-12-29/README.md) showed two faults: writing made with the skill looked no less like AI, and fixing that made it less enjoyable. These two rounds tested the repairs. Round 1 used version 0.3 with the first repairs added. Round 2 used the further repairs that became 0.4.0, on two pieces only.

## Method

- New [briefs](BRIEFS.md): short story, two chapters from the middle of a novel, three-minute documentary, poem, picture-book story and a funny Short.
- One AI writer used the skill, another did not. Same model, same briefs.
- **AI look:** four reviewers scored single pieces, never two versions of the same thing. Three human pieces were mixed in.
- **Quality:** two other reviewers read the pairs, each in the opposite order, and were not told that AI was the subject.

## Round 1

AI look runs from 0 (surely a person) to 100 (surely AI). Each figure is the average of two reviewers.

| Piece | AI look, with | without | Quality of 10, with | without | Both readers chose |
|---|---|---|---|---|---|
| Short story | 77 | 88 | 8.5 | 8.0 | **With** |
| Novel chapters | 79 | 91 | 8.0 | 8.5 | Without |
| Documentary | 80 | 88 | 6.5 | 8.0 | Without |
| Poem | 78.5 | 70 | 8.5 | 7.5 | **With** |
| Children's story | 75 | 84.5 | 8.5 | 7.75 | **With** |
| Funny Short | 81 | 82 | 8.25 | 7.0 | **With** |
| **Average** | **78.4** | **83.9** | **8.0** | **7.8** | **4 of 6 with the skill** |
| Three human pieces | 6 | | | | |

**The cold read, done by one writer alone,** improved the short story and harmed the documentary and the novel. It left the other three unchanged.

## What was repaired between the rounds

- A lone writer may now make only safe changes, not cut endings or jokes.
- The skill asked for planted payoffs and then marked them as a fault. The tightness setting now decides.
- True stories no longer stop at the tensest moment to discuss sources.
- The sign list is read before drafting, not only afterwards.
- New help for children's stories, middle chapters, comic timing and unattended work.

## Round 2, the two that lost

| Piece | AI look, with | without | Quality, with | without | Readers chose |
|---|---|---|---|---|---|
| Novel chapters, same brief | 80 | 85 | 8.5 | 8.0 | **Both with** |
| Six-minute documentary | 78 | 85 | 7.75 | 7.75 | One each |

One reviewer scored each piece for AI look. The documentary used the [first test's Waratah brief](../2026-12-29/briefs/BRIEFS.md), because an example in the repaired skill gave away the ending of the Woltemade one. That example was removed and the spoiled attempt was not counted. The short documentary itself was therefore not retested here. The version without the skill is the [first test's script](../2026-12-29/without-skill/long_video.md).

## What this shows

- **Quality:** the skill now helps a little on most forms. It was clearly liked more for the poem, children's story and funny Short.
- **AI look:** about 5 points lower than without the skill. **It still reads as AI**, near 80, where the human pieces scored 3 to 20.
- **What reviewers still see:** everything pays off, every scene ends on a clever line, all the speakers are equally dry, and exact details are spread too evenly.

## Limits

- All writers and reviewers were the same AI model family. No people took part.
- Round 2 reused two briefs that the skill had met before: the novel brief from round 1, and the Waratah brief from the first test.
- One attempt per piece. Gaps of half a point or a few percent may be chance.
- Two of the three human pieces were amateur stories with rough edges, which makes them easy to spot. The third was a published picture book, which some reviewers partly recognised.
- The same script without the skill, on the Waratah, scored 70 for AI look in the first test and 85 here. That is how much this score can move by chance.
- Small wording changes were made to the skill after round 2: one line on what to do when form rules and the sign list disagree.

## Comparison pieces

- Maya Fowler, "Tortoise Finds His House", [African Storybook](https://africanstorybook.org), CC BY, by way of [global-asp/asp-source](https://github.com/global-asp/asp-source).
- Two stories from the public [WritingPrompts dataset](https://huggingface.co/datasets/euclaise/writingprompts) (test rows 1167 and 1412). Spelling was corrected and a closing note removed for the test. They belong to their authors, so they are not copied here.

Woltemade facts came from the [Wikipedia article](https://en.wikipedia.org/w/index.php?title=Wolraad_Woltemade&oldid=1372581386), which asks for better sources. Check others before reusing the scripts.

## The pieces

[With the skill](with-skill/) | [Before its cold read](with-skill-before-cold-read/) | [Without the skill](without-skill/) | [Repaired version](repaired/). All AI-written, published as they came.
