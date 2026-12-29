# Task Planner: project plan and Sprint 1

**Start date:** Tue 29 Dec 2026  **Review date (day 7):** Mon 4 Jan 2027

**Repo:** https://github.com/LJiyo/Personal-Task-Planner

## Why I'm building this

My ideas, tasks and plans are scattered across different places, and I lose track of them. This tool gives them one home.

It also does three things for my job search:

- gets my Python back in practice
- gives me a finished project to link to
- gives me a true, specific answer to "how do you check what an AI agent writes?"

## Sprint 1 goal

> I can capture an idea in seconds and see what needs doing this week.

If a piece of work doesn't serve that sentence, it goes in the backlog.

## What Sprint 1 is

A command-line planner in Python that runs on my PC.

| Part | Choice | Why |
|---|---|---|
| Language | Python 3.11 (already installed) | The language I most want to refresh |
| Storage | `sqlite3` (built in) | One local file, no server |
| Commands | `argparse` (built in) | Nothing extra to install |
| Tests | `pytest` | The only package to install |
| CI | GitHub Actions | I've used it on Hopping Turtle |
| Board | GitHub Issues and Projects | The plan sits next to the code |

**Keep my data out of the repo.** The repo will be public, and my tasks are private. Store the database in my user folder (for example `~/.planner/planner.db`), never in the project folder. Add `*.db` to `.gitignore` as a backup.

**Not in Sprint 1:** syncing. If I install it on both my PC and laptop, each one has its own separate list.

## Sprint 1 backlog

Command names are suggestions. Change them if something else feels quicker to type.

### Story 1: Tests run on every push
*As a developer, I want tests to run automatically, so I catch problems early.*

- [ ] The repo has a `.gitignore`, a virtual environment and one passing test
- [ ] GitHub Actions runs `pytest` on every push
- [ ] I've seen it fail once on purpose, then pass again

### Story 2: Capture an idea
*As a scattered thinker, I want to save an idea with one command, so I don't lose it.*

- [ ] `plan add "look into AWS free tier"` saves to the inbox
- [ ] `plan inbox` lists what I've saved
- [ ] Empty text is rejected with a clear message
- [ ] Ideas are still there after I close the terminal

### Story 3: Turn an idea into a task
*I want to give an idea a due date, so it becomes a plan.*

- [ ] `plan schedule 3 2027-01-15` turns inbox item 3 into a task due that day
- [ ] The item leaves the inbox
- [ ] Impossible dates (such as 2027-02-30) and unknown item numbers give a clear message

### Story 4: Track progress
*I want to change a task's status, so I can see how it's going.*

- [ ] A task can be `todo`, `doing` or `done`
- [ ] Finished tasks are hidden from the normal list, but not deleted

### Story 5: Attach notes
*I want to add notes to a task, so I remember what could affect its timeline.*

- [ ] `plan note 3 "waiting on a reply"` adds a note
- [ ] A task can have several notes, shown when I view it

### Story 6: See my agenda
*I want one view of what's due, so I know what to do next.*

- [ ] `plan agenda` shows overdue first, then today, then the rest of this week
- [ ] Finished tasks don't appear
- [ ] Tests cover: yesterday, today, the last day of the week, the day after it, and an empty agenda

*Decision for me:* does "this week" mean until Sunday, or the next seven days? Pick one and write it in the README.

## Seven-day plan

I moved the automatic tests to day 1. A story only counts as done when its tests pass in CI, so CI has to exist first.

| Day | Work |
|---|---|
| 1 (Tue 29 Dec) | Set up the board. Story 1 |
| 2 (Wed 30 Dec) | Story 2 |
| 3 (Thu 31 Dec) | Story 3 |
| 4 (Fri 1 Jan) | Stories 4 and 5 |
| 5 (Sat 2 Jan) | Story 6 |
| 6 (Sun 3 Jan) | README, and catch up on anything unfinished |
| 7 (Mon 4 Jan) | Sprint review and retrospective |

**If I fall behind,** cut in this order: notes (Story 5), then statuses other than done (part of Story 4). Protect Stories 1, 2, 3 and 6, because they are the sprint goal. A missed day means a smaller sprint, not a failed one.

## Definition of done

A story is done when:

- [ ] every acceptance check above is ticked
- [ ] its tests pass in GitHub Actions
- [ ] I can explain every line of it without looking anything up
- [ ] `VERIFICATION.md` has an entry, if an AI agent wrote any of it
- [ ] the README shows how to use it

## My daily routine

**Start (2 minutes).** Write three lines in `STANDUP.md`:

```
## Day __
Yesterday:
Today:
Blocked by:
```

**During.** Work on one story at a time. When a new idea arrives, add it as a GitHub Issue in the backlog and go back to the story. New ideas don't join the current sprint.

**End.** Commit, push, check that CI is green, and move the card on the board.

## Working with Claude Code

1. Write down what the piece should do *before* asking for it.
2. Try the core logic myself first, at least for Stories 3 and 6. That's where the Python practice is.
3. Ask for one small piece at a time, not a whole story.
4. Read every changed line before accepting it. Ask about anything I don't understand.
5. Check unfamiliar functions against the official Python docs.
6. Write at least one test myself that tries to break it.
7. Record what I found in `VERIFICATION.md`.

### VERIFICATION.md entry template

```
## [Story and piece], [date]
What I asked for:
What I checked (read the code, tests, docs, tried by hand):
What was wrong or surprising:
What I changed, rejected or rewrote, and why:
What I'm still unsure about:
```

"Nothing was wrong" is a fine answer when it's true. The entries where something *was* wrong are the ones worth talking about in an interview.

## Day 7

**Sprint review.** Use the planner for real: add five things that are on my mind, schedule two, and check the agenda. Did I meet the sprint goal? Take a screenshot for the README.

**Retrospective.** Write it in `RETRO.md`:

```
## Sprint 1
Went well:
Didn't go well:
One thing to change next sprint:
```

## Later backlog

One stage at a time, in this order. Choose the next one after the retrospective, based on what I missed most while using it.

- **Stage 2:** a local web page with a calendar, using the same database
- **Stage 3:** use it on my phone, and share one list between PC, laptop and phone
- **Stage 4:** the "smart" part, such as suggesting what to do next or warning about clashing deadlines

## Describing it honestly

- **Fair to say:** "Planned as a one-week sprint, with user stories and a definition of done on GitHub Projects."
- **Avoid:** "Used Scrum". Scrum is a team framework, and this is a solo version of it.
- **Only claim what happened.** If I finish four stories, the CV describes four stories.

## First steps

- [x] Pick a name and a start date
- [x] Create the GitHub repo
- [ ] Clone it
- [ ] Copy this file into it
- [ ] Add the six stories as GitHub Issues and put them on a board
- [ ] Start Story 1
