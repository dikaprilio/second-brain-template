# Working together

Make a small change where the next reader will look for it. A quick capture can be a single line. For a correction, show what changed, when you checked and the strongest source you can share.

## Before you share

- Check the repository's visibility and who can read the proposed change. Use fictional examples in a public template. Keep internal work in a separate private copy.
- Keep credentials, private messages, personal records, confidential agreements and raw exports outside Git. Describe a restricted source without including access links or sensitive excerpts.
- Review the staged patch with `git diff --cached`. Inspect attachments and filenames separately. Ignore rules only help with untracked files. They cannot protect material already committed.
- If a credential is exposed, revoke or rotate it immediately and follow [GitHub's removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## Editing a shared notebook

1. Find the current project or area from [Home](HOME.md). Check the date and scope of the evidence. When sources conflict, write down the uncertainty and ask the owner.
2. Use a branch and a pull request for shared changes. Link affected notes in both directions where useful. A maintainer can merge an editorial fix. A decision needs confirmation from its owner.
3. Record changed choices in [Decisions](decisions/README.md). Keep proposals, approval, delivery and verified outcomes distinct. Link the task tracker for assignments.
4. Ask a reviewer to follow the links from Home. For personal use, do the same check yourself.

## Checks

GitHub Actions runs Markdown lint, unit tests and local link checks on pushes to main and pull requests. Run the following commands from the root of a local checkout.

```sh
python3 -m unittest discover -s tools
python3 tools/brain.py check
python3 tools/brain.py review
npx --yes markdownlint-cli2@0.24.2 "**/*.md"
```

The Python tools use Git and Python 3.10+. The optional lint command needs Node.js and npm. The checker reads tracked and non-ignored Markdown files. Use simple relative inline links, ATX headings (starting with `#`) and optional `**Review by** YYYY-MM-DD` lines. It checks local paths, simple heading fragments and date syntax. It skips external URLs and code examples. Complex Markdown needs manual review. Check privacy separately.

Review suggestions are advisory. Notes in the working folders are considered findable when reachable through Markdown links from Home. A due review or an unlinked note never blocks a quick capture.
