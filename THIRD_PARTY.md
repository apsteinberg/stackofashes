# Third-party material

## Adapted skills

These are in `skills/` and differ from upstream.

### scientific-eda

- Source: https://github.com/ericmjl/skills, `skills/scientific-eda`
- Upstream commit: `d33d7b8bd6b03e9c9a91830f46245f6c3fde00da`
- Author: Eric Ma
- License: MIT, declared in the skill's frontmatter. The upstream repo has no LICENSE file and no copyright line to reproduce.
- Changes: one folder per analysis with a co-authored `lab_notebook.md`, Rmarkdown support, marimo cell and plot conventions, default plot style, issue tracking, a check for editable SVG text, and `scripts/check_marimo.py`.

### handoff

- Source: https://github.com/mattpocock/skills, `skills/productivity/handoff`
- Upstream commit: `558baad362af1352fb24c7998d758ba15ed8d581`
- License: MIT, copyright (c) 2026 Matt Pocock. The full notice is below.
- Changes: writes to `lab_notebook.md` instead of a temporary file, checks commits, pushes and worktrees, lists outputs that git does not hold, and lets the agent start the skill from a plain request.

### interrogate

- Source: https://github.com/cursor/plugins, `pstack/skills/interrogate`
- Upstream commit: `af458a9b16b38f5777f6961c27cd628910380dfa`
- License: MIT, copyright (c) 2026 Lauren Tan. The full notice is below.
- Changes: no longer needs Cursor, the `arena` and `in-your-own-words` skills, or model settings in `~/.cursor`. Adds a check for private data, requires a human to approve the merge, and lets the agent start the skill from a plain request.

## Unchanged upstream skills

These come from git submodules. The submodule pin is the exact version, and the table gives the pin at the first commit of this repo.

| Submodule | Commit | Skills | License |
|---|---|---|---|
| `vendor/mattpocock-skills` | `558baad362af1352fb24c7998d758ba15ed8d581` | `grilling`, `grill-me`, `diagnosing-bugs`, `research` | MIT, copyright (c) 2026 Matt Pocock |
| `vendor/cursor-plugins` | `af458a9b16b38f5777f6961c27cd628910380dfa` | `bro`, `unslop` from `pstack` | MIT, copyright (c) 2026 Lauren Tan |

## License notices

### mattpocock/skills

> MIT License
>
> Copyright (c) 2026 Matt Pocock
>
> Permission is hereby granted, free of charge, to any person obtaining a copy
> of this software and associated documentation files (the "Software"), to deal
> in the Software without restriction, including without limitation the rights
> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all
> copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
> SOFTWARE.

### cursor/plugins, pstack

> MIT License
>
> Copyright (c) 2026 Lauren Tan
>
> Permission is hereby granted, free of charge, to any person obtaining a copy
> of this software and associated documentation files (the "Software"), to deal
> in the Software without restriction, including without limitation the rights
> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all
> copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
> SOFTWARE.
