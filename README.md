# Second brain

A Markdown notebook for one person or a small team. Pick up a project after a month away and find **what to do next, why it matters, and where the evidence lives**.

[Home](HOME.md) · [Inbox](INBOX.md) · [Questions](QUESTIONS.md) · [Weekly review](REVIEW.md) · [Templates](templates/README.md) · [Bahasa Indonesia](docs/mulai.md)

## Start in five minutes

1. Choose **Use this template → Create a new repository** on GitHub. Choose **Private** for personal or internal notes. Check [what stays out](CONTRIBUTING.md#before-you-share).
2. In your copy, add one line to the [inbox](INBOX.md). Try `- [ ] Can a guest run the demo?` so it appears in the review queue.
3. Copy the [project template](templates/project.md) into `projects/`. Give it an outcome and one next action. Link it from [Home](HOME.md) and the [project list](projects/README.md).
4. Turn the inbox line into a question, a test or a decision on that project. Cross it off in the inbox. Set aside ten minutes for the [first review](REVIEW.md).

You can do all of this in GitHub or a text editor. To use Obsidian, open the repository folder as a vault and choose Markdown links with paths relative to the current file.

## Follow one real-world problem

*“Can people finish the workshop on a borrowed laptop?”* Follow a [fictional workshop](examples/README.md) from a rough question to a [failed rehearsal](examples/rehearsal.md), a [change of plan](examples/browser-first.md) and a [checklist the next host can reuse](examples/preflight.md).

The example stays in its own folder. Your working pages start empty.

## Where things belong

| When you want to… | Open |
| --- | --- |
| Finish something with an end date | [Projects](projects/README.md) |
| Maintain a standard over time | [Areas](areas/README.md) |
| Find a source, lesson or procedure | [Resources](resources/README.md) |
| Understand why a choice changed | [Decisions](decisions/README.md) |
| Recover a past outcome | [Archive](archive/README.md) |

Keep daily assignments in your task tracker if you have one. Link to that tracker from the project. Keep the reasoning here.

## Optional tools

From a local Git checkout with Python 3.10 or newer, try these commands. No packages or API keys are required.

```sh
python3 tools/brain.py new project "Run a repair cafe"
python3 tools/brain.py review
python3 tools/brain.py check
```

`new` creates a dated note and links it from its folder. `review` lists unchecked inbox items, unresolved questions, due dates for review and notes you can't reach from Home. `check` checks local links and review dates. See [how the checks work](CONTRIBUTING.md#checks).

[Research behind the design](docs/design.md) · [Working together](CONTRIBUTING.md) · [Assistant instructions](AGENTS.md) · [MIT license](LICENSE)
