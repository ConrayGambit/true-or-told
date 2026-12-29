# True or Told

A storytelling skill for Claude and other agents that read `SKILL.md`. It works for the screen and the page: Shorts, documentaries, ads, short stories, novels, memoirs, children's books and more.

It asks one question first: **is this true, or is it told?** True stories, invented stories, stories based on real events and legends each get their own rules for facts, twists, dialogue and labels.

## What it does

- **Truth first.** For anything not purely fiction, you get a list of what happened, what someone claims, what is uncertain and what is invented.
- **One story, page to screen and back.** See [The Green Cup](examples/the-green-cup.md), written both ways.
- **Humaniser built in.** It fixes the shape of a story before the words, then removes the usual machine signs.
- **Southern African storytelling.** Call and answer, returning song, openings and closes, and how to credit and ask permission. This part needs contributors.
- **Honest sources.** [sources.md](skills/true-or-told/references/sources.md) says what was read in full, in part, or only through summaries.

## Install

**Claude app:** zip the `skills/true-or-told` folder and upload it as a custom skill in the app's settings. Menu names and plan limits can change.

**Claude Code:** copy `skills/true-or-told` into `~/.claude/skills/` for all projects, or `.claude/skills/` for one.

## Try it

- "Write a 40-second Short about a lighthouse keeper who vanished."
- "Turn this news story into a documentary script. Keep claims and facts apart."
- "Here is my short story. Why does it sound like AI?"
- "Plan a children's book with a song that comes back."

## Status

Version 0.1. One worked example, no benchmark yet. Test results, good or bad, are welcome.

## Help wanted

- Storytellers and first-language speakers of southern African languages: corrections to [southern-african.md](skills/true-or-told/references/southern-african.md) come first.
- Side-by-side tests with and without the skill.

Please do not submit text copied from books, or traditional stories you do not have permission to share.

## Similar projects

[Storycraft](https://github.com/Murisixz/storycraft), [Story Skills](https://github.com/danjdewhurst/story-skills) for novels with a continuity checker, [Sepia](https://github.com/Nanako0129/sepia) for repairing AI-sounding fiction.

## Licence

MIT. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md). Written with the help of Claude.
