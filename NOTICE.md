# Notice

Suture has its own license in `LICENSE`. This file lists the parts of Suture that come from other projects, with the license of each part.

## Lucide icons

The file `app/icons.blood` holds the drawings of 84 icons of Lucide: the SVG elements of each icon as they are in its file, and the same shapes as move, line and curve commands.

- Project: Lucide, <https://lucide.dev>
- Package: `lucide-static`, version 0.564.0, the files `icons/NAME.svg`
- License: ISC, with parts from Feather under MIT

The script `app/icons_gen.py` writes `app/icons.blood` from the package. To add an icon, add its file name to the list in the script and run the script again. `docs/LOOK.md` section 10 has the command.

```
ISC License

Copyright (c) for portions of Lucide are held by Cole Bemis 2013-2026 as part of Feather (MIT). All other copyright (c) for Lucide are held by Lucide Contributors 2026.

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

---

The MIT License (MIT) (for portions derived from Feather)

Copyright (c) 2013-2026 Cole Bemis

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## T3 Code

The look of the Suture window follows T3 Code. The Blood code is new. These parts come from the T3 Code source:

- The look values: each color, size, radius, shadow and text style in `app/theme.blood`. `docs/LOOK.md` gives the source file and line of each value.
- The star field of the sidebar in `app/stage.blood`: its colors, its stars, its two cloud shapes and its fade. Source: `apps/web/src/components/SidebarStageBackdrop.tsx` and `apps/web/src/index.css`.
- The shapes of the filled status marks in `app/icons.blood` (`mark_span`). Source: `apps/web/src/components/Icons.tsx`.
- The Claude mark and the Codex mark in `app/icons.blood` (`CLAUDE_MARK_PATH` and `CODEX_MARK_PATH`). Source: `apps/web/src/components/logoPaths.ts`.
- The rules for the monogram and the color of a project in `app/theme.blood` (`monogram_letters` and `monogram_hue`). Source: `packages/shared/src/projectMonogram.ts` and `apps/web/src/projectIdentity.ts`.
- The thread and turn rules in `pkg/turns`. `pkg/turns/NOTICE.md` lists their source files.

- Project: T3 Code, <https://github.com/pingdotgg/t3code>
- Commit: `edfaf0103da478655746a6cfa63ad30ebb79c785`
- License: MIT

```
MIT License

Copyright (c) 2026 T3 Tools Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Provider marks

The Claude mark is a trademark of Anthropic. The Codex mark is a trademark of OpenAI. Suture shows each mark only to name the agent of a thread. Suture is a fan project and is not part of T3 Code, Anthropic or OpenAI.
