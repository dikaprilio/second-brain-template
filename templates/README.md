# Note templates

Choose the smallest page that fits. For a fragment, use the [inbox](../INBOX.md).

| Template | Use it for | Save in |
| --- | --- | --- |
| [Project](project.md) | One outcome with a finish line | [projects](../projects/README.md) |
| [Meeting](meeting.md) | What changed, what remains open and who follows up | [projects](../projects/README.md) |
| [Area](area.md) | A recurring responsibility | [areas](../areas/README.md) |
| [Decision](decision.md) | A choice someone might question later | [decisions](../decisions/README.md) |
| [Source](source.md) | What you observed and the limits of the evidence | [resources](../resources/README.md) |
| [Note](note.md) | One idea worth finding again | [resources](../resources/README.md) |
| [Guide](guide.md) | A procedure with a way to check the result | [resources](../resources/README.md) |

## By hand

Copy the raw Markdown into a new file such as `projects/repair-cafe.md`. Replace the title and prompts, removing unused sections. Link the file from its folder's README and from the page where you'd look for it. Use a link like `[repair cafe](projects/repair-cafe.md)` on [Home](../HOME.md).

## From a terminal

Run `python3 tools/brain.py new decision "Use the library meeting room"` from the repository root. Use the lowercase template name. The tool fills the title and adds a dated file to the corresponding list. You still choose what belongs on Home.

## Review dates

To put any note in the review queue, add a line such as `**Review by** 2027-03-15` on its own. Use the date you want to revisit the content. Remove that line or set a new date once you have checked the note.
