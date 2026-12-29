# Contributing

Help is welcome, especially from writers, storytellers and people who can test. The most useful jobs, each with a target, are listed in [SCORES.md](SCORES.md#where-it-needs-help).

## Easiest: score a few pieces

1. Pick a pair from the list below. Ask a friend to give you the two versions without saying which is which.
2. Choose the one you would publish and say why in a line. Give each a score out of 10 if you like.
3. Open an issue with your votes. Say that you are a person, and whether you could guess which was which.

**Where the pairs are**

| Pieces | With the skill | Without |
|---|---|---|
| Short story, poem, children's story, funny Short, 3-minute documentary | [v0.4 with](tests/2026-12-29-v0.4/with-skill/) | [v0.4 without](tests/2026-12-29-v0.4/without-skill/) |
| Novel chapters | [v0.4 repaired](tests/2026-12-29-v0.4/repaired/) | [v0.4 without](tests/2026-12-29-v0.4/without-skill/) |
| Crime story, romantic comedy, true Short | [v0.5 with](tests/2026-12-29-v0.5/with-skill/) | [v0.5 without](tests/2026-12-29-v0.5/without-skill/) |
| 3-minute documentary on the 1842 ride (`ride`) | [v0.5 repaired](tests/2026-12-29-v0.5/repaired/) | [v0.5 without](tests/2026-12-29-v0.5/without-skill/) |
| 6-minute documentary on the Waratah | [v0.4 repaired](tests/2026-12-29-v0.4/repaired/waratah.md) | [first test, without](tests/2026-12-29/without-skill/long_video.md) |
| Birkenhead (`wreck`), Titanic (`wireless`), Kgobadi family (`trek`) | [v0.6 first try, with](tests/2026-12-29-v0.6/first-try/with-skill/) | [without](tests/2026-12-29-v0.6/first-try/without-skill/) |
| Slocum (`storm`), Box Brown (`box`), Shackleton (`station`) | [v0.6 second try, with](tests/2026-12-29-v0.6/second-try/with-skill/) | [without](tests/2026-12-29-v0.6/second-try/without-skill/) |

The two pieces made from people's own accounts are not published.

## Run a new test

1. Write a new brief. Do not reuse one that the skill's own examples mention.
2. Have the same AI model write it twice: once with the skill, once without. Name the model and the skill version.
3. Hide which is which, and mix the order. Use readers who did not write the pieces.
4. Score quality from 1 to 10 and choose one version. For AI look, score single pieces from 0 (surely a person) to 100 (surely AI), with some human pieces mixed in.
5. Add one line per score to [scores.csv](tests/scores.csv) and one per vote to [choices.csv](tests/choices.csv). Copy an existing line and keep the wording exact, or the program will not count it: `kind` is `fiction`, `true` or `own words`, `arm` and `chose` are `with skill` or `without skill`, `measure` is `quality` or `ai_look`. For human comparison pieces, `kind` is `human` and `arm` is `human piece`. `test`, `round` and `piece` must be the same in both files. Name human scorers "person 1", "person 2" and so on. Fact checks go in [facts.csv](tests/facts.csv).
6. Run `python tests/summarise.py` and update the tables in SCORES.md.
7. Share the pieces and say what went wrong. Bad results are as welcome as good ones.

## Change the skill

- One idea per change, in plain words. Say which problem it fixes.
- Show a before and after, and a test if you can.
- Take something out when you put something in. The skill should not keep growing.
- Name your source and say whether you read it in full, in part or as a summary.
- Do not add passages from copyrighted books, or traditional stories you do not have permission to share.
- Say if you used AI.

The isiXhosa, isiZulu and Sesotho parts are parked, but corrections to [southern-african.md](skills/true-or-told/references/southern-african.md) from first-language speakers are welcome.

By contributing you agree that your work is shared under the same terms as the project: free for anyone, with no conditions.
