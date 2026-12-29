# True or Told

**A storytelling skill for the screen and the page.** It starts with one question: is this true, or is it told?

[![Version 0.6.0](https://img.shields.io/badge/version-0.6.0-blue)](CHANGELOG.md) [![Licence MIT-0](https://img.shields.io/badge/licence-MIT--0-green)](LICENSE) [![Status early](https://img.shields.io/badge/status-early-orange)](ROADMAP.md)

For Claude and other AI agents that read `SKILL.md`. Use it for invented stories in any form, and for your own notes and drafts. It can also check a true story against its sources, though that part is new and untested.

## What it does

| | |
|---|---|
| **Truth first** | True stories, inventions, stories based on fact, and legends are each treated differently. For anything not purely fiction, it lists what happened, what is claimed, what is uncertain, what is often told wrongly and what is invented. |
| **True stories: checks, does not style** | In our tests its writing rules made true stories worse. So the AI writes them its own way first, and the skill then checks every line against the sources. |
| **Few questions** | Three at most, before it starts. |
| **Tight, natural or loose** | It picks how neat the plot should be. Say "tighter" or "looser" to change it. |
| **Your own words** | Give it rough notes or a voice recording. It keeps your words, adds nothing you did not say, and asks when something is missing. [Example](examples/own-words.md). |
| **Comments on a draft** | What works, then up to four problems with quotes. It does not rewrite unless you ask. |
| **Page to screen and back** | See [The Green Cup](examples/the-green-cup.md), written both ways. |
| **Cold read** | One reader looks for machine habits, and a second must prefer each change or it is dropped. That is strict because the cold read has [mostly made pieces worse](SCORES.md#is-it-worth-using). |
| **Southern African storytelling** | Call and answer, returning song, openings and closes, and how to credit and ask permission. |

## Install

1. Click **Code**, then **Download ZIP**, and unzip it. Or run `git clone https://github.com/ConrayGambit/true-or-told`.
2. **Claude app:** zip the `skills/true-or-told` folder and upload it as a custom skill in the app's settings. Menu names and plan limits can change.
   **Claude Code:** copy `skills/true-or-told` into `~/.claude/skills/` for all projects, or `.claude/skills/` for one.
3. Start a new chat and try the lighthouse line below. It should ask whether the story is true or invented.

To update, download again and replace the folder.

## Try it

- "Write a 40-second Short about a lighthouse keeper who vanished."
- "Check this documentary script against these sources. Keep claims and facts apart."
- "Here is my short story. Why does it sound like AI?"
- "Plan a children's book with a song that comes back."
- "This happened to me. Make it a short piece, but it must still sound like me." Then paste your rough notes.

## Does it work?

Partly. Here is the short version, with and without the skill. The scores come from versions 0.4 to 0.6 drafts. **Version 0.6.0 itself has not been scored.** [All scores, costs and data](SCORES.md).

| Since version 0.4 | With | Without |
|---|---|---|
| Fiction, reader votes | **14 of 16** | 2 of 16 |
| Fiction, quality of 10 | **8.4** | 7.8 |
| True stories, reader votes | 6 of 38 | **32 of 38** |
| Small factual slips, 15 true pieces each, two checkers added, written with rules now removed | **7** | 22 |
| Followed its rules in 18 requests, two markers ([two marks disputed](SCORES.md#following-instructions)) | **36 of 36** | 26 of 36 |
| First reply found more useful | 10 of 36 | **21 of 36** |
| AI look of invented pieces, lower is better | 81 | 85 |

- **Use it for** fiction, and when you want careful, predictable answers.
- **Do not use it** to style true stories. We tried two repairs, and [both failed](tests/2026-12-29-v0.6/README.md).
- **Do not use it** to pass as human. Its invented pieces still look AI-made, and 81 against 85 is too close to call. Two pieces built mostly from a person's own words scored 14 and 10, close to human writing at about 7.
- **Weak spot:** its first replies. The plain answer was often found more useful, partly because the skill stops to ask.
- **Limits:** every writer and scorer so far was Claude, and most briefs outside the true stories had one attempt. A test with people comes next. [You can help](SCORES.md#where-it-needs-help).

## Project pages

| Page | What is in it |
|---|---|
| [Scores](SCORES.md) | Is it worth using? Every score, what it costs, where help is needed |
| [Version history](CHANGELOG.md) | What changed and why |
| [Roadmap](ROADMAP.md) | The finish line for 1.0, known problems, proposals |
| [Credits and sources](CREDITS.md) | Every person, video, book and repository used |
| [Tests](tests/README.md) | Methods, results, limits and test pieces |
| [Contributing](CONTRIBUTING.md) | How to help |

## Licence

Free for anyone, for any use, including commercial. No permission, payment or credit needed ([MIT No Attribution](LICENSE)). One adapted list keeps its original author's notice, already included in [NOTICE.md](skills/true-or-told/NOTICE.md).
