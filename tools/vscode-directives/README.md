# LeeKB directives for VS Code

Colours the site's markdown directives in `.mdx` files, on top of the MDX extension's own
highlighting:

- block directives: `:::example[Pause and classify]`, `::::exercise{#id file="..."}`, the closing `:::`
- one-line directives: `::quiz{src="numbers"}`, `::see-also{src="..."}`
- inline references: `:ref{#statement}`, `:ref[custom text]{#numbers/even-odd}`
- inline maths: `$$x + 3 = 7$$`

The directive name, its `[label]`, its `#id` and each `key="value"` get their own colours from your
theme. Directive names and their colons are bold, set by `editor.tokenColorCustomizations` in the
repo's `.vscode/settings.json` (a grammar can't set font style on its own).

## Install

In VS Code, open the command palette and run **Developer: Install Extension from Location…**, then
pick this folder (`tools/vscode-directives`). Reload the window when asked. To update it after a
change here, run the same command again.

There is no build step: the extension is only `package.json` and the grammar in `syntaxes/`.
