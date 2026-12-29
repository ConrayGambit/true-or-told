# Contributing

Help is welcome, especially from writers, storytellers and people who can test. The most useful jobs, each with a target, are listed in [SCORES.md](SCORES.md#where-it-needs-help).

## Easiest: score a few pieces

1. Pick a brief from the [tests](tests/README.md). Ask a friend to give you the two versions without saying which is which.
2. Choose the one you would publish and say why in a line. Give each a score out of 10 if you like.
3. Open an issue with your votes. Say that you are a person, and whether you could guess which was which.

## Run a new test

1. Write a new brief. Do not reuse one that the skill's own examples mention.
2. Have the same AI model write it twice: once with the skill, once without. Name the model and the skill version.
3. Hide which is which, and mix the order. Use readers who did not write the pieces.
4. Score quality from 1 to 10 and choose one version. For AI look, score single pieces from 0 (surely a person) to 100 (surely AI), with some human pieces mixed in.
5. Add one line per score to [scores.csv](tests/scores.csv) and one per vote to [choices.csv](tests/choices.csv). Name human scorers "person 1", "person 2" and so on.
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
