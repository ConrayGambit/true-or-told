# True or Told

A storytelling skill for Claude and other agents that read `SKILL.md`. It works for the screen and the page: Shorts, documentaries, ads, short stories, novels, memoirs, children's books and more.

It asks one question first: **is this true, or is it told?** True stories, invented stories, stories based on real events and legends each get their own rules for facts, twists, dialogue and labels.

## What it does

- **Truth first.** For anything not purely fiction, it makes a list before writing: what happened, what someone claims, what is uncertain, what is often told wrongly and what is invented. You see all of it, or only the problems, depending on the piece.
- **Tight, natural or loose.** It picks how neat a plot should be and tells you. Say "tighter" or "looser" to change it.
- **At most three questions** before it starts.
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

Version 0.2. Changed after a first test by its author. One worked example, no independent test yet. Test results, good or bad, are welcome.

## Help wanted

- Storytellers and first-language speakers of southern African languages: corrections to [southern-african.md](skills/true-or-told/references/southern-african.md) come first.
- Side-by-side tests with and without the skill.

Please do not submit text copied from books, or traditional stories you do not have permission to share.

## Similar projects

[Storycraft](https://github.com/Murisixz/storycraft), [Story Skills](https://github.com/danjdewhurst/story-skills) for novels with a continuity checker, [Sepia](https://github.com/Nanako0129/sepia) for repairing AI-sounding fiction.

## Licence

MIT. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md). Written with the help of Claude.
