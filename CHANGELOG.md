# Version history

Newest first. Each version is also a tag in this repository.

## 0.6.0 (29 December 2026)

**Why:** a fourth test, on true stories only, using real first-person records. See [the results](tests/2026-12-29-v0.6/README.md).

**Changed**
- The skill no longer uses its own writing rules on true stories. Two new sets of rules were tried. Blind AI readers preferred the versions written without the skill in 27 of 30 votes, so neither set was kept.
- True stories are now written first without the skill's rules, then checked line by line. This check has not been tested as a separate step.
- New rule for invented stories: "hide the meaning, never the events."

**Fixed after a reader's complaint**
- The Green Cup example never said what had happened to the mother, so its ending made no sense. Rewritten.
- That should have been caught, so the whole repository was read again, this time by four fresh AI readers as well. About 40 instructions in the skill were unclear, contradicted each other or led nowhere, and were corrected. Examples: the user's own true story had two opposite procedures, an advert with missing facts was both refused and required, and there was no way to ask only for a fact-check.
- Pages that claimed more than the tests show were corrected: the cold read's poor results were missing from SCORES.md, two marks were disputed but not mentioned, and gaps in AI look were shown as gains although they could be chance.

**Added**
- `true-stories.md`, all 30 test pieces, the two failed sets of rules, and data files for the fact checks and the cold read.
- Where to find each pair, for people who want to score them.

## 0.5.2 (29 December 2026)

No change to the skill itself.

- [SCORES.md](SCORES.md): is it worth using, every score, what it costs, and where help is needed.
- Scores, votes and marks as data files, with a small program that rebuilds the tables.
- The 18 requests were also answered without the skill and marked blind. The skill follows its rules better, but its first replies were found less useful.
- Contribution guide rewritten around testing.
- Corrected: invented pieces scored 75 to 91 for AI look since 0.4, not "85 to 90".

## 0.5.1 (29 December 2026)

- Video guidance extended from four more videos on [Kallaway's channel](https://youtube.com/@kallawaymarketing): the lines right after the opening, plain stakes, linking one question to the next, and selling or teaching.
- Last addition before the test with people. Not tested yet.

## 0.5.0 (29 December 2026)

**Why:** an outside-style review of the whole repository, 18 test requests, and the first test of the full two-reader check. See [the results](tests/2026-12-29-v0.5/README.md).

**Added**
- `own-words.md`: working from the user's own notes or recording, commenting on a draft, light editing, and turning a piece into another form. The README promised this, but the skill had no instructions for it.
- What to do with no way to look things up, an unproven accusation about a named person, or missing advert facts.
- A clear finish line for version 1.0.
- A second example, install steps and an index of the tests.

**Changed**
- The skill now also starts when someone wants comments or edits, not only new writing.
- Editing comes before the cold read, so it cannot undo the reader's choice.
- The cold read says what it can and cannot do, and tries adding something true about a person before cutting.
- isiXhosa, isiZulu and Sesotho work is parked.

**Fixed**
- The fixed "one or two loose ends" line clashed with tight pieces.
- Test pages now say which version each round used, which briefs were reused, and that the short documentary lost in 0.4.
- AI-look figures in the README and roadmap were rounded wrongly.
- Missing credits added.

## 0.4.0 (29 December 2026)

**Why:** repairs from new tests with new pieces. See [the results](tests/2026-12-29-v0.4/README.md).

**Added**
- Children's stories, middle chapters of a novel, comic timing, and how to handle work when nobody can answer.
- "Let life in": loose ends, returning things that change, and endings that go stiff, from a reading of Forster's *Aspects of the Novel*.
- Short documentary length.

**Changed**
- Cold read rebuilt as four steps: sceptic, edit, reader, decide. A writer working alone may make only safe changes.
- The sign list is read before drafting as well as after.
- The tightness setting decides how much should pay off.

**Fixed**
- The skill asked for payoffs and then marked them as a fault.
- True stories could stop at the tensest moment to discuss sources.
- A line in `humanise.md` had landed in the middle of a list.
- The rest of the *Poetics* has been read, and the source list says so.

## 0.3.0 (29 December 2026)

**Why:** a blind test showed that 0.2.0 did not make writing look less machine-made. See [the results](tests/2026-12-29/README.md).

**Added**
- `cold-read.md`: two separate readers, one looking for machine habits, one judging quality. A change stays only if it passes both.
- `forms.md`: poetry, audio and comedy, which were almost missing.
- A short table of the rules that matter most for each kind of piece.
- Test briefs, all test pieces and results, published in full.
- Roadmap, contribution guide, citation file and full credits.

**Changed**
- Self-scoring removed. The skill must quote its weakest line and replace it.
- The user's length beats the tables, and the skill says what it counted.
- Licence changed from MIT to MIT No Attribution, so there are no conditions.

**Fixed**
- One line in `humanise.md` could be read as "avoid real places and names".
- Stage advice that did not suit radio.

## 0.2.0 (29 December 2026)

- Truth list made before the script every time, except for pure fiction. New heading: often told wrongly.
- Tightness setting: tight, natural or loose. The skill picks, the user adjusts.
- Four ending types, and a warning about repeating the same mood and ending.
- At most three questions before writing. Word count added to the final check.

## 0.1.0 (29 December 2026)

- First public version: true or invented, video, shots, structures, literature, southern African storytelling, humanising and sources.
