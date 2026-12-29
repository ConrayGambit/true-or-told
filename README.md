# True or Told

**A storytelling skill for the screen and the page.** It starts with one question: is this true, or is it told?

[![Version 0.4.0](https://img.shields.io/badge/version-0.4.0-blue)](CHANGELOG.md) [![Licence MIT-0](https://img.shields.io/badge/licence-MIT--0-green)](LICENSE) [![Status early](https://img.shields.io/badge/status-early-orange)](ROADMAP.md)

For Claude and other AI agents that read `SKILL.md`. Use it for Shorts, documentaries, ads, short stories, novels, memoirs, poems, radio, comedy and children's books.

## What it does

| | |
|---|---|
| **Truth first** | True stories, inventions, stories based on fact, and legends each get their own rules. For anything not purely fiction, it lists what happened, what is claimed, what is uncertain, what is often told wrongly and what is invented, before writing. |
| **Few questions** | Three at most, before it starts. |
| **Tight, natural or loose** | It picks how neat the plot should be. Say "tighter" or "looser" to change it. |
| **Page to screen and back** | See [The Green Cup](examples/the-green-cup.md), written both ways. |
| **Cold read** | One reader looks for machine habits, another guards the quality. |
| **Southern African storytelling** | Call and answer, returning song, openings and closes, and how to credit and ask permission. |

## Install

**Claude app:** zip the `skills/true-or-told` folder and upload it as a custom skill in the app's settings. Menu names and plan limits can change.

**Claude Code:** copy `skills/true-or-told` into `~/.claude/skills/` for all projects, or `.claude/skills/` for one.

## Try it

- "Write a 40-second Short about a lighthouse keeper who vanished."
- "Turn this news story into a documentary script. Keep claims and facts apart."
- "Here is my short story. Why does it sound like AI?"
- "Plan a children's book with a song that comes back."

## Does it work?

Partly, and we publish the evidence.

- **Quality:** in the [latest blind tests](tests/2026-12-29-v0.4/README.md), both readers preferred the skill's version in four of six pieces. After repairs they also preferred its novel chapters, and split on a long documentary.
- **Looking AI-made:** a little better, not solved. Its writing scored about 79 out of 100 for AI look, against about 85 without the skill. Human pieces scored 3 to 20.
- **Limits:** all the reviewers so far were AI, with one attempt per piece.

## Project pages

| Page | What is in it |
|---|---|
| [Version history](CHANGELOG.md) | What changed and why |
| [Roadmap](ROADMAP.md) | Known problems, next repairs, proposals |
| [Credits and sources](CREDITS.md) | Every person, video, book and repository used |
| [Latest tests](tests/2026-12-29-v0.4/README.md), [first test](tests/2026-12-29/README.md) | Method, results, limits and all test pieces |
| [Contributing](CONTRIBUTING.md) | How to help |

## Licence

Free for anyone, for any use, including commercial. No permission, payment or credit needed ([MIT No Attribution](LICENSE)). One adapted list keeps its original author's notice, already included in [NOTICE.md](skills/true-or-told/NOTICE.md).
