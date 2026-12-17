# What makes a second brain useful?

Try a handoff. Could a teammate who missed the last meeting find the next action, explain the decision behind it and check the source? For a personal notebook, try the same test after a month away.

## Capture a thought before filing it

[Bernstein and colleagues](https://people.csail.mit.edu/emax/papers/TOIS-a24-bernstein-vankleek.pdf) studied 27 knowledge workers across five organizations. They identified a need for quick entry, flexible content and visible reminders. Give rough thoughts one obvious inbox. A line like “Can we test the workshop setup on a borrowed laptop?” is enough. Save tags and filing for review.

## Organize around what happens next

[Tiago Forte’s PARA and CODE methods](https://fortelabs.com/blog/basboverview/) address two different questions. PARA helps decide where to look. CODE stands for Capture, Organize, Distill and Express. In practice, you can jot down a question, connect it to a project, extract one lesson and share a guide.

| If you need… | Try… | Example |
| --- | --- | --- |
| A result by a deadline | Project | Run Saturday’s workshop |
| A standard to maintain | Area | Keep workshops accessible |
| A reusable reference | Resource | Laptop setup checklist |
| A past outcome | Archive | Last season’s workshop recap |

Forte describes processing his inbox about once a week. In this template’s [weekly review](../REVIEW.md), take one question from the inbox, link it to the project, summarize what the test uncovered and put the fix in the checklist. Link the finished checklist from the project so the next organizer can use it.

## Connect the evidence to the choice

Andy Matuschak recommends [one coherent idea per enduring note](https://notes.andymatuschak.org/Evergreen_notes_should_be_atomic) and [links that reveal relationships](https://notes.andymatuschak.org/Evergreen_notes_should_be_densely_linked). Give the link a job in the sentence. For example, “The borrowed laptop blocked installation, so we added a browser exercise.” Link the observation to the test log and the exercise to the checklist.

For a consequential choice, adapt [Michael Nygard’s decision records](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions). Record the context, choice, status and trade-offs. If a later decision replaces it, mark the original as superseded and link to its replacement. Keep the project page pointed at the current choice.

## Keep the notebook portable and safe to share

- **Use relative Markdown links.** [GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#relative-links) resolves them within the current branch. [Obsidian](https://obsidian.md/help/links) supports Markdown links too. Check incoming links after moving or archiving a note.
- **Choose visibility before adding real notes.** [GitHub lets you choose visibility for a new copy](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template). Use a private copy for internal work. For public examples, invent the details. [Review staged changes](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) with `git diff --cached` and inspect attachments separately before committing.
