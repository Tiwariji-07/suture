# Look specification

This file is the contract for the look of the Suture window. The target is the T3 Code window with its stock theme. Each builder reads this file and builds one part of the window.

## 0. How to read this file

- One CSS pixel of T3 Code is one point in Suture.
- Source paths are in the T3 Code checkout `~/Documents/oss/_ref/t3code` at commit `edfaf010`.
- `css` means `apps/web/src/index.css`.
- `C/` means `apps/web/src/components/`.
- `B/` means the Blood checkout `~/Documents/oss/_ref/blood/pkg/`.
- A colour with alpha has two forms: the source form (for example "white 8%") and the flat form on a given ground. Suture draws the flat form with `ui.Color.over_srgb`.
- Tailwind 4 is not installed in the reference checkout. The default Tailwind numbers (spacing, text sizes, shadows) come from the Tailwind 4 defaults. Section 9 lists them as not verified in the source.

### What "stock theme" means

On the desktop, the stock theme has no theme id. The colours are the plain `:root` values of `css:1324-1451`, and the sidebar values of `css:1456-1500`. The id `t3-code` belongs to the phone client (`packages/shared/src/themePalettes.ts:3`). On the desktop that id resolves to no palette, so the plain values apply (`apps/web/src/themePalette.ts:548-556, 870-874`). The table `T3_CODE_DARK_THEME_COLORS` in `themePalettes.ts:182-244` is the phone palette. Do not copy it. Its canvas is `#0a0a0a`, and the desktop canvas is `#000000` (`themePalette.ts:466-477`).

The contrast setting is at its default (`css:125-127`). Thus each `--contrast-*` variable equals its base variable.

### Derived values

`color-mix(in srgb, A p%, B)` is `A*p + B*(1-p)` for each channel. `color-mix(in srgb, A p%, transparent)` is A with alpha p. The flat values in this file come from these two rules.

## 1. Tokens

### 1.1 Surfaces and text

| # | Role | CSS variable | Dark | Light | Source |
|---|---|---|---|---|---|
| 1 | canvas | `--background` | `#000000` | `#fcfcfc` | css:1327, 1408 |
| 2 | chrome (window ground) | `--app-chrome-background` | `#000000` | `#fcfcfc` | css:1328 |
| 3 | card | `--card` | `#111111` | `#ffffff` | css:1337, 1411. Dark is neutral-950 97% + white 3% |
| 4 | popover | `--popover` | `#111111` | `#ffffff` | css:1339, 1413 |
| 5 | raised surface | `--surface-raised` | `#111111` | white 20% | css:1335, 1409 |
| 6 | text | `--foreground` | `#f5f5f5` | `#18181b` | css:1336, 1410 |
| 7 | reply text | foreground 90% | `#dcdcdc` on canvas | `#2f2f32` on canvas | C/ChatMarkdown.tsx:2754 |
| 8 | muted text | `--muted-foreground` | `#a1a1a1` | `#71717b` | css:1346, 1419 |
| 9 | placeholder | `--placeholder` | `#a1a1a1` | `#71717b` | css:1347 |
| 10 | label (main column) | `--secondary-label` | `#a1a1a1` | `#71717b` | css:1348 |
| 11 | muted icon | `--icon-muted` | `#a1a1a1` | `#71717b` | css:1349 |
| 12 | secondary fill | `--secondary` | white 3%, `#080808` on canvas | `#fafafa` | css:1343, 1416 |
| 13 | muted fill | `--muted` | white 3%, `#080808` on canvas | `#fafafa` | css:1345, 1418 |
| 14 | accent fill (hover of buttons) | `--accent` | white 4%, `#0a0a0a` on canvas, `#1b1b1b` on card | `#f4f4f5` | css:1356, 1420 |
| 15 | text on accent | `--accent-foreground` | `#f5f5f5` | `#18181b` | css:1357, 1421 |
| 16 | border | `--border` | white 8%, `#141414` on canvas, `#242424` on card | `#e4e4e7` | css:1363, 1428 |
| 17 | input border | `--input` | white 11%, `#1c1c1c` on canvas | `#d4d4d8` | css:1364, 1429 |
| 18 | focus ring | `--ring` | `#346bf1` | `#1b4ed8` | css:1365 |
| 19 | primary | `--primary` | `#346bf1` | `#1b4ed8` | css:1341, 1415. `oklch(0.571 0.21 264)` and `oklch(0.488 0.217 264)` |
| 20 | text on primary | `--primary-foreground` | `#ffffff` | `#ffffff` | css:1342 |
| 21 | user bubble | `--message-surface` | `#1e1e1e` | `#ebebed` | css:1351, 1423 |
| 22 | text in user bubble | `--message-foreground` | `#f5f5f5` | `#18181b` | css:1352 |
| 23 | send button | `--message-action` | `#346bf1` | `#1b4ed8` | css:1353 |
| 24 | send button hover | `--message-action-hover` | `#2f60d9` | `#3160db` | css:1355. Primary 90% + canvas 10% |
| 25 | code panel ground | `--code-background` | `#101010` | `#ffffff` | css:1396. Card 90% + canvas 10% |
| 26 | code block fill in chat | input 32% (dark), secondary (light) | `#090909` on canvas | `#fafafa` | C/chat/MarkdownCodeBlock.tsx:69 |
| 27 | inline code fill | foreground 10% | `#181818` on canvas | `#e5e5e6` on canvas | css:2467 |
| 28 | scroll bar thumb | `--app-scrollbar-thumb` | white 36%, `#5c5c5c` on canvas | `#d9d9d9` | css:129, 190 |
| 29 | scroll bar thumb hover | `--app-scrollbar-thumb-hover` | white 45%, `#737373` on canvas | `#bfbfbf` | css:130, 191 |

### 1.2 Sidebar

The sidebar has its own values for some variables (`css:1456-1500`). Inside the sidebar, use this table.

| # | Role | CSS variable | Dark | Light | Source |
|---|---|---|---|---|---|
| 30 | sidebar ground | `--sidebar` | `#000000` | `#fafafa` | css:1467, 1480, 1488 |
| 31 | sidebar text | `--sidebar-foreground` | `#f1f3f7` | `#18181b` | css:1468, 1479, 1489 |
| 32 | sidebar muted text | `--sidebar-muted-foreground` | `#a3a3a3` | `#71717b` | css:1469, 1485 |
| 33 | sidebar label (row metadata) | `--secondary-label` | `#8f8f8f` | `#71717b` | css:1498 |
| 34 | sidebar icon | `--sidebar-icon-color` | `#8b8b8b` | `#86858e` | css:138-142. Muted text 85% + sidebar 15% |
| 35 | sidebar muted icon | `--icon-muted` | `#a3a3a3` | `#71717b` | css:1349, 1485 |
| 36 | row hover | `--sidebar-row-hover` | `#131314` | `#fcfcfc` | css:1471, 1492. Dark is sidebar text 8% |
| 37 | row active (the open thread, and a pressed row) | `--sidebar-row-active` | `#1b1b1b` | `#ffffff` | css:1472, 1493. Dark is sidebar text 11% |
| 38 | row selected (multiple selection) | `--sidebar-row-selected` | `#111111` | `#ffffff` | css:1473, 1494. Dark is sidebar text 7% |
| 39 | sidebar border | `--sidebar-border` | white 8%, `#141414` | `#e4e4e7` | css:1474, 1486, 1495 |
| 40 | sidebar control surface | `--sidebar-control-surface` | `#0a0a0a` | `#f4f4f5` | css:1470, 1484, 1491 |
| 41 | sidebar accent (hover of small ghost buttons) | `--accent` in the sidebar | `#191a1d` | `#f4f4f5` | css:1461, 1482 |
| 42 | group title at rest | sidebar text 75% | `#b5b6b9` | `#505053` | C/sidebar/SidebarThreadGroup.tsx:388-390 |

In the light appearance an active or selected row also has a 1 point inside ring of sidebar border 70%, `#ececee` (`C/sidebar/SidebarThreadRow.tsx:1304-1306`).

### 1.3 Status colours

| # | Role | CSS variable | Dark | Light | Source |
|---|---|---|---|---|---|
| 43 | error | `--error`, `--destructive` | `#fb414a` | `#fb2c36` | css:1358, 1362, 1424 |
| 44 | error text | `--error-foreground` | `#ff6467` | `#c10007` | css:1359, 1425 |
| 45 | error surface | `--error-surface` | error 16%, `#280a0c` on canvas | error 8%, `#fcecec` on canvas | css:1361, 1427 |
| 46 | failed tool icon | `--tool-error-icon` | `#fca5a5` | `#fb2c36` | css:1360, 1426 |
| 47 | warning | `--warning` | `#fe9a00` | `#fe9a00` | css:1380 |
| 48 | warning text | `--warning-foreground` | `#ffb900` | `#bb4d00` | css:1381, 1439 |
| 49 | warning surface | `--warning-surface` | warning 16%, `#291900` on canvas | warning 8%, `#fcf4e8` on canvas | css:1382, 1440 |
| 50 | success | `--success` | `#00bc7d` | `#00bc7d` | css:1378 |
| 51 | success text | `--success-foreground` | `#00d492` | `#007a55` | css:1379, 1438 |
| 52 | info | `--info` | `#2b7fff` | `#2b7fff` | css:1367 |
| 53 | info text, links | `--info-foreground` | `#51a2ff` | `#1447e6` | css:1368, 1430 |
| 54 | needs input | indigo-300, indigo-600 | `#a3b3ff` | `#4f39f6` | C/sidebar/SidebarThreadRow.tsx:766 |
| 55 | diff added text | `--diff-addition-foreground` | `#00d492` | `#007a55` | css:2665 |
| 56 | diff removed text | `--diff-deletion-foreground` | `#ff6467` | `#c10007` | css:2666 |
| 57 | diff added base | `--diff-addition` | `#00bc7d` | `#00bc7d` | css:2663 |
| 58 | diff removed base | `--diff-deletion` | `#fb414a` | `#fb2c36` | css:2664 |
| 59 | stop button | destructive 90% | `#e23a43` on canvas | `#fb414a` on white | C/chat/ComposerPrimaryActions.tsx:187 |
| 60 | terminal cursor | `--terminal-cursor` | `#b4cbff` | `#26384e` | css:1400, 1448 |
| 61 | terminal selection | `--terminal-selection-background` | `rgb(180 203 255)` 25% | `rgb(37 63 99)` 20% | css:1401, 1449 |
| 62 | search match | search match background | `#8c6c1f`, text `#f5f5f5` | `#ffde8b`, text `#21180a` | css:535-541 |
| 63 | active search match | active match background | `#eea52b`, text `#21180a` | `#eea52b`, text `#21180a` | css:548-552 |

The terminal ground and text are the canvas and the text colour (`css:1398-1399`).

### 1.4 Composer and overlays

| # | Role | Dark | Light | Source |
|---|---|---|---|---|
| 64 | composer surface | `#111111` at 80%, `#0e0e0e` on canvas | white at 80%, `#fefefe` on canvas | C/chat/ComposerSurface.tsx:16-17, 21. css:156 |
| 65 | composer outline, 1 point | white 5%, `#1a1a1a` on the composer | black 8%, `#eaeaea` on the composer | C/chat/ComposerSurface.tsx:16-17, 34 |
| 66 | composer top highlight, 1 point inside | white 3% | none | C/chat/ComposerSurface.tsx:17, 34 |
| 67 | menu and popover surface | popover at 84%, `#0f0f0f` on canvas | `#ffffff` | css:637-647 |
| 68 | menu and popover border | text 10%, `#262626` on the menu | text 10%, `#e8e8e8` | css:649-654 |
| 69 | tooltip surface | `#111111` | `#ffffff` | C/ui/tooltip.tsx:190, 230 |
| 70 | tooltip border | white 8%, `#242424` on card | `#e4e4e7` | C/ui/tooltip.tsx:230 |
| 71 | key chip border | text 15%, `#252525` on canvas | text 15% | C/ui/kbd.tsx:18 |
| 72 | key chip fill (default kind) | text 7%, `#111111` on canvas | text 7%, `#ececed` | C/ui/kbd.tsx:19 |
| 73 | provider badge fill, no accent | text 24% + canvas, `#3b3b3b` | text 10% + canvas, `#e5e5e6` | C/chat/ProviderInstanceIcon.tsx:163-164 |

The composer, the menus and the popovers have a blur of what is behind them: 16 points dark, 12 points light (`css:155, 192`). Section 6 gives the substitute.

### 1.5 Star field colours

These values are the same in the dark and the light appearance (`css:887-899`).

| # | Role | CSS variable | Hex |
|---|---|---|---|
| 74 | sky, top stop | `--stage-night-top` | `#32155b` |
| 75 | sky, middle stop | `--stage-night-mid` | `#151443` |
| 76 | sky, bottom stop | `--stage-night-bottom` | `#07152f` |
| 77 | cloud highlight | `--stage-night-highlight` | `#4ea4ff` |
| 78 | cloud second colour | `--stage-night-secondary` | `#696fea` |
| 79 | cloud third colour | `--stage-night-tertiary` | `#a85bea` |
| 80 | stars | `--stage-night-line` | `#e4eaff` |
| 81 | glow centre | `--stage-night-glow-highlight` | `#5165d8` |
| 82 | glow middle | `--stage-night-glow-secondary` | `#283075` |
| 83 | sparkles | `--stage-night-sparkle` | `#c8d7ff` |

### 1.6 Brand and project colours

| # | Role | Value | Source |
|---|---|---|---|
| 84 | Claude mark | `#d97757` | C/chat/ProviderInstanceIcon.tsx:44, 53 |
| 85 | Codex mark | white (dark), black (light) | C/chat/ProviderInstanceIcon.tsx:43 |
| 86 | project monogram ink | Tailwind colour at step 400 (dark) and 600 (light), 18 hues | apps/web/src/projectIconColors.ts:10-117 |
| 87 | project monogram tile | the ink at 14% | C/ProjectMonogram.tsx:30 |

Monogram inks, dark then light: gray `#99a1af` `#4a5565`, red `#ff6467` `#e7000b`, orange `#ff8904` `#f54900`, amber `#ffb900` `#e17100`, yellow `#fdc700` `#d08700`, lime `#9ae600` `#5ea500`, green `#05df72` `#00a63e`, emerald `#00d492` `#009966`, teal `#00d5be` `#009689`, cyan `#00d3f2` `#0092b8`, sky `#00bcff` `#0084d1`, blue `#51a2ff` `#155dfc`, indigo `#7c86ff` `#4f39f6`, violet `#a684ff` `#7f22fe`, purple `#c27aff` `#9810fa`, fuchsia `#ed6aff` `#c800de`, pink `#fb64b6` `#e60076`, rose `#ff637e` `#ec003f`. These hex values are the Tailwind 4 defaults. See section 9.

### 1.7 Radii, borders, shadows, focus

| Item | Value | Source |
|---|---|---|
| radius sm | 4 | css:338, 1326 |
| radius md | 6 | css:339 |
| radius lg and control radius | 8 | css:135, 340 |
| radius xl | 12 | css:341 |
| radius 2xl | 16 | css:342 |
| radius 3xl | 20 | css:343 |
| `rounded` | 4 | Tailwind default |
| capsule | half of the height | `rounded-full` |
| border width | 1 | Tailwind default |
| focus ring | 2 points, inside the edge, colour token 18. Some rows use the ring at 70% | css:912-916. C/ui/button.tsx:12 |
| disabled | opacity 64% | C/ui/button.tsx:12 |
| shadow xs | 0 1 2 black 5% | Tailwind default |
| shadow sm | 0 1 3 black 10%, and 0 1 2 -1 black 10% | Tailwind default |
| shadow md | 0 4 6 -1 black 10%, and 0 2 4 -2 black 10% | Tailwind default |
| shadow lg | 0 10 15 -3 black 10%, and 0 4 6 -4 black 10% | Tailwind default |
| composer shadow | light: 0 1 2 black 5%. Dark: none | css:241. C/chat/ComposerSurface.tsx:41 |
| menu and popover shadow | light: 0 16 40 -18 black 55%. Dark: 0 18 44 -18 black 80% | C/ui/menu.tsx:69. C/ui/popover.tsx:170 |
| tooltip shadow | shadow md at 5% | C/ui/tooltip.tsx:230 |
| control highlight | inside, 0 1, white 16% | css:236 |
| control pressed | inside, 0 1, black 8% | css:237 |
| scroll bar | 6 wide, radius 3, track clear | css:124, 2140-2155 |
| top fade of the message list | 24 high | css:170, 661-698 |

## 2. Type

### 2.1 Families

| Use | Stack | License | Source |
|---|---|---|---|
| sans | `-apple-system, BlinkMacSystemFont, "Inter Variable", "Segoe UI", system-ui, sans-serif` | On macOS the first name wins. That is the system face (SF Pro). It is an Apple system font: an app can use it through the system font API, and cannot ship the file. Inter Variable is the fallback on other systems. Its license is the SIL Open Font License 1.1. | css:214-215. apps/web/src/main.tsx:6 |
| mono | `ui-monospace, "SF Mono", "SFMono-Regular", Menlo, Consolas, "Liberation Mono", monospace` | On macOS this is SF Mono, an Apple system font with the same terms. Menlo is also a macOS system font. | css:216-217. apps/web/src/appearanceFonts.ts:17-18 |

Suture needs no font file. `ui.FACE_REGULAR`, `FACE_MEDIUM`, `FACE_SEMIBOLD` and `FACE_BOLD` are the system face, and `ui.FACE_MONO` is SF Mono (`B/ui/mac/metal_mac.m:1028-1061`).

Default sizes: interface 16, prompt 14, code 13 (`packages/contracts/src/settings.ts:195, 203, 211`).

### 2.2 Text styles

Sizes and line heights are in points. Tracking is in points at the given size.

| # | Style | Size | Line | Weight | Tracking | Tailwind classes | Used for |
|---|---|---|---|---|---|---|---|
| 1 | body | 14 | 22.75 | 400 | 0 | `text-sm leading-relaxed` | reply text, user bubble, composer text, placeholder, tool rows, "Worked for" row |
| 2 | ui | 14 | 20 | 400 | 0 | `text-sm` | menu items, thread title of a settled thread |
| 3 | ui medium | 14 | 20 | 500 | 0 | `text-sm font-medium` | thread title, group header, breadcrumb, buttons, search field, model name, approval title |
| 4 | brand | 14 | 20 | 500 | -0.35 | `text-sm font-medium tracking-tight` | the text "Suture" in the sidebar header |
| 5 | small | 12 | 16 | 400 | 0 | `text-xs` | project name, time, environment line, counts, timestamps, status line, tab label |
| 6 | small medium | 12 | 16 | 500 | 0 | `text-xs font-medium` | section headers, status label on a row, panel title, key chip, inline action words |
| 7 | tooltip | 12 | 16.5 | 400 | 0 | `text-xs leading-snug` | tooltip text |
| 8 | tiny | 11 | 16 | 400 | 0 | `text-2xs` | status in the panel header |
| 9 | micro | 10 | 14 | 500 | 0 | `text-3xs`, badge size sm | small badges |
| 10 | badge tab | 9 | 9 | 700 | 0.225 | 9 px, `font-bold leading-none tracking-wide` | provider initials beside a 14 point mark |
| 11 | badge tab large | 10 | 10 | 700 | 0.25 | 10 px, same | provider initials on a 20 point mark |
| 12 | monogram | 8.25 in a 16 box | none | 700 | fitted to 6 or 12 wide | mono | project monogram tile |
| 13 | heading 1 | 20 | 26 | 600 | 0 | css:2190 | Markdown h1 |
| 14 | heading 2 | 18 | 23.4 | 600 | 0 | css:2194 | Markdown h2 |
| 15 | heading 3 | 16 | 20.8 | 600 | 0 | css:2198 | Markdown h3 |
| 16 | heading 4 to 6 | 14 | 18.2 | 600 | 0 | css:2202 | Markdown h4, h5, h6. h6 has the muted colour |
| 17 | strong | body | body | 700 | 0 | css:2478 | bold text in Markdown |
| 18 | inline code | 11.9 mono | body | 400 | 0 | css:2462-2471 | `code` in a sentence |
| 19 | code block | 13 mono | 17.875 | 400 | 0 | `leading-snug`, css:2064-2068 | fenced code |
| 20 | code header | 11 mono | 16 | 400 | 0 | `font-mono text-2xs` | language name of a code block |
| 21 | table | 14 | 22.75 | 400, head 600 | 0 | css:2595-2627 | Markdown tables |
| 22 | footnote | 12 | body | 400 | 0 | css:2434-2440 | footnotes |
| 23 | menu shortcut | 12 | 16 | 500 | 1.2 | `text-xs font-medium tracking-widest` | key hint in a menu item |
| 24 | diff count | 12 mono | 16 | 400 | 0 | `font-mono` in `text-xs` | "+12 -3" |

Sources for the size classes: `css:226-233` (11, 10, 8 and 7 point sizes) and the Tailwind 4 defaults for 12, 14, 16, 18 and 20.

Numbers use equal-width digits (`tabular-nums`) in times, counts and durations.

## 3. Layout numbers

| Item | Value | Source |
|---|---|---|
| spacing unit | 4 | Tailwind default `--spacing` |
| top bar height (sidebar header, chat header, panel tab strip) | 52 | css:159 |
| sidebar width, default | 256 | C/threadSidebarWidth.ts:2 |
| sidebar width, minimum | 208, or the width of the brand row if that is more | C/threadSidebarWidth.ts:3-17 |
| sidebar width, maximum | window width minus 640 | C/threadSidebarWidth.ts:5, 19-24 |
| sidebar, collapsed | 0. The sidebar goes fully off the window | C/AppSidebarLayout.tsx:501. C/ui/sidebar.tsx:431 |
| sidebar, collapse by drag | when the drag goes under 25% of the minimum width | C/ui/sidebar.tsx:38, 669 |
| sidebar resize strip | 16 wide on the edge. A 2 point line of the sidebar border colour shows on hover | C/ui/sidebar.tsx:741 |
| sidebar right border | 1 | C/ui/sidebar.tsx:449 |
| sidebar content inset | 8 | css:136 |
| sidebar row content inset | 10 | css:143 |
| sidebar control gap | 8 | css:137 |
| title bar control size | 28 | css:161, 184 |
| title bar control gap | 12 | css:162 |
| left edge of the sidebar toggle | 10. With the macOS window buttons: 90 | css:164-167. C/AppSidebarLayout.tsx:74, 472-476 |
| left edge of the brand text | toggle left + 28 + 12. That is 50, or 130 with the window buttons | C/ui/sidebar.tsx:282-283 |
| right inset of the window controls | 12 | css:168 |
| chat header side padding | 20 | C/ChatView.tsx:4244 |
| message column, maximum width | 736 | css:171 |
| message column, side gutter | 48. Below a window width of 640: 12 | css:2975-3009 |
| space above the first message | 16 | C/chat/MessagesTimeline.tsx:208 |
| right panel width, default | 540 | apps/web/src/hooks/usePreviewPanelInlineSize.ts:19 |
| right panel width, minimum | 360 | usePreviewPanelInlineSize.ts:15 |
| right panel width, maximum | the least of: 70% of the window width, the row width minus 360, the row width minus 640 | usePreviewPanelInlineSize.ts:16-18, 63, 100-104 |
| right panel left border | 1, border colour | C/preview/PreviewPanelShell.tsx:199 |
| right panel as a sheet | below a window width of 980 | apps/web/src/rightPanelLayout.ts:1 |
| terminal panel height | 280 default, 180 minimum, 75% maximum | already in `app/theme.blood` |
| icon size, default in a button | 16 | C/ui/button.tsx:12 |
| icon stroke | 1.75 in a 24 unit box. At 16 points that is 1.17. At 14: 1.02. At 12: 0.875 | css:1977-1980 |
| icon stroke in tool rows | 2 in a 24 unit box. At 16 points that is 1.33 | C/chat/TimelineWorkGroupRows.tsx:660, 842 |

### 3.1 Buttons

All buttons have radius 8, a 1 point clear border, weight 500 and a press scale of 0.97 (`C/ui/button.tsx:12`).

| Size name | Box | Icon | Text | Source |
|---|---|---|---|---|
| `icon` | 32 x 32 | 16 | none | C/ui/button.tsx:23 |
| `icon-sm` | 28 x 28 | 16 | none | C/ui/button.tsx:29 |
| `icon-xs` | 24 x 24 | 14 | none | C/ui/button.tsx:33-34 |
| `icon-micro` | 20 x 20, radius 4 | 12 | none | C/ui/button.tsx:26-27 |
| `default` | height 32, side padding 11 | 16 | 14 | C/ui/button.tsx:22 |
| `sm` | height 28, side padding 9, gap 6 | 16 | 14 | C/ui/button.tsx:42 |
| `xs` | height 24, side padding 7, gap 6 | 14 | 12 | C/ui/button.tsx:51 |
| `micro` | height 20, side padding 5, radius 4 | 12 | 11 | C/ui/button.tsx:38-39 |

| Variant | Rest | Hover and pressed | Source |
|---|---|---|---|
| `ghost` | clear fill, text colour, icon in the muted text colour | accent fill | C/ui/button.tsx:64-65 |
| `ghost-muted` | clear fill, text and icon in the muted text colour | accent fill, text colour | C/ui/button.tsx:66-67 |
| `default` | primary fill, white text, shadow xs of primary 24%, control highlight | primary 90% | C/ui/button.tsx:58-59 |
| `outline` | fill: input 32% (dark), popover (light). Border: input. Shadow xs at 5% | fill: input 64% (dark), accent 50% (light) | C/ui/button.tsx:79-80 |
| `media-navigation` | clear fill, white 90% text and icon | white 10% fill, white text | C/ui/button.tsx:8-9, 78 |

Toggle, variant `ghost`, size `sm` (`C/ui/toggle.tsx:7, 21, 27-28`): box 28 x 28, radius 8, icon 16 at opacity 80%. Hover: accent fill. On: accent fill and the text colour. Disabled: muted text colour, no opacity change.

## 4. Regions

Each region lists its elements in drawing order. "Rest", "hover" and the other words are states.

### 4.1 Star field of the sidebar

The source is `C/SidebarStageBackdrop.tsx`. T3 Code shows it when the build channel is "nightly" (`:14-25`). Suture draws it always, as part of the look.

**Box.** At the top of the sidebar, full sidebar width, 80 high, under the header controls (`:60`).

**Art space.** The art has a height of 96 units. One unit is 80/96 = 0.8333 points. The art starts at the left edge and repeats to the right (`:12, 120`). All coordinates below are in art units.

Layers, in order:

1. **Sky** (`:125-137, 197`). A linear gradient from point (24, 0) to point (264, 96). It mirrors past each end. Stops: 0 is token 76, 0.5 is token 75, 1 is token 74.
2. **Glow** (`:138-153, 192-194, 198`). One glow in each tile of 640 units. An ellipse with centre (216, 18), radii 120 and 84, turned 137 degrees. Stops from the centre: 0 is token 81 at alpha 0.4, 0.5 is token 82 at alpha 0.16, 1 is alpha 0.
3. **Stars** (`:75-104, 166-191, 199`). A tile of 288 x 96 units that repeats. Dots in token 80. Each entry is x, y, radius, alpha:
   `14 10 0.6 0.85`, `38 22 0.4 0.55`, `58 8 0.5 0.7`, `84 16 0.4 0.5`, `104 7 0.6 0.8`, `126 20 0.4 0.55`, `148 11 0.5 0.7`, `170 24 0.4 0.5`, `192 9 0.6 0.8`, `214 18 0.4 0.55`, `236 8 0.5 0.7`, `258 20 0.45 0.6`, `278 11 0.55 0.75`, `26 34 0.4 0.45`, `118 34 0.4 0.45`, `202 32 0.4 0.5`, `268 34 0.4 0.45`.
   Three sparkles in token 83 at alpha 0.7: a plus sign with arms of 1.5 units, line width 0.6, round ends, at (70, 28), (160, 36) and (246, 26).
4. **Clouds** (`:154-165, 201-213`). Two shapes, each with a blur of 4 units. They do not repeat. Fill: a linear gradient from (0, 60) to (288, 96). Stops: 0 is token 77 at alpha 0.5, 0.52 is token 78 at alpha 0.62, 1 is token 79 at alpha 0.5. The second cloud has a further alpha of 0.8.
   - Cloud 1: `M-12 88C-12 74 0 63 14 63C18 50 30 41 44 41C58 41 70 49 74 62C79 57 86 54 94 54C110 54 123 66 124 82C132 83 138 88 141 96H-12V88Z`
   - Cloud 2: `M150 96C151 84 161 75 173 75C176 64 186 57 198 57C210 57 220 64 223 75C231 75 238 80 241 87C250 87 257 91 260 96H150Z`
5. **Fade to the sidebar** (`css:720-741`). Two effects, both top to bottom over the 80 point box.
   - A mask: full to 55% of the height (44 points), then a linear fall to clear at 92% (73.6 points).
   - A cover in the sidebar ground colour (token 30). Alpha by height: 0 at 28%, 0.10 at 40%, 0.30 at 52%, 0.58 at 64%, 0.82 at 75%, 0.96 at 85%, 1 at 93%.

**Controls on the field.** The sidebar toggle, the brand text and the two history buttons use white inks (variant `media-navigation`).

**Send button.** With the field on, the send button of the composer shows the same art in its circle, with a white arrow (`C/chat/ComposerPrimaryActions.tsx:513-515, 540-544`). The circle shows art units 96 to 192 across, at 32/96 scale (`C/SidebarStageBackdrop.tsx:121`). Hover: brightness 110%.

### 4.2 Window header and sidebar header

Source: `C/sidebar/SidebarChrome.tsx:57-220`, `C/AppSidebarLayout.tsx:398-425`, `C/ui/sidebar.tsx:469-498`.

The sidebar header is a row, 52 high, right padding 12, gap 8. The whole row moves the window.

| Order | Element | Geometry | Rest | Other states |
|---|---|---|---|---|
| 1 | star field | section 4.1 | | |
| 2 | sidebar toggle | 28 x 28, radius 8. Left edge at 10, or at 90 with the window buttons. Centred in the 52 height. It stays in place when the sidebar closes | icon `panel-left-close` 16, white 90% | hover: white 10% fill, white icon. Sidebar closed: icon `panel-left`, variant `ghost` on the canvas. Focus: ring |
| 3 | brand text "Suture" | starts at toggle left + 40. Height 28. Style 4 | white | on a sidebar with no field: sidebar text colour |
| 4 | back button | `icon-sm` 28 x 28, 4 after the brand text | icon `arrow-left` 14, white 90% | hover: white 10% fill. Disabled: opacity 64%. Tooltip "Go back" with the key, under the button |
| 5 | forward button | `icon-sm`, directly after the back button | icon `arrow-right` 14 | same |

T3 Code shows a logo and the word "Code" in this place (`:205-219`). Suture shows only the text "Suture".

### 4.3 Search row

Source: `C/sidebar/SidebarThreadHeader.tsx:65-200`, `C/Sidebar.tsx:3851-3931`.

The row is in a block with 8 padding on all sides, directly under the header. It does not scroll with the list. Row: gap 4.

| Order | Element | Geometry | Rest | Other states |
|---|---|---|---|---|
| 1 | search field | height 32, takes the free width, radius 6, side padding 8, gap 8 | clear fill, sidebar muted text | hover and focus: row hover fill, sidebar text. Focus: 1 point inside ring, ring colour 70% |
| 2 | search icon | `search` 16, token 34 | | |
| 3 | field text | style 3. Placeholder "Search" in the sidebar muted text colour | | |
| 4 | clear button | `icon-micro` 20 x 20, icon `x` 12, variant `ghost-muted`. Only while there is a query | | |
| 5 | filter button | 28 x 28, radius 8, icon `list-filter` 16, token 34 | | hover: row hover fill, icon in sidebar text. Pressed: row active fill |
| 6 | new thread button | 28 x 28, radius 8, icon `square-pen` 16, token 34 | | same. Tooltip "New thread" with the key. Disabled: opacity 64% |

### 4.4 Group headers

The thread list is a block with 8 padding on all sides. It scrolls. It has a fade of 12 at the top and the bottom edge and no scroll bar (`C/ui/sidebar.tsx:848-855`).

**Thread group header.** Source: `C/sidebar/SidebarThreadGroup.tsx:346-480`. This is the header with the collapse arrow and the counts.

| Order | Element | Geometry | Rest | Other states |
|---|---|---|---|---|
| 1 | row | 36 high: 4 clear at the top, then a 32 high button. Radius 6. Left padding 6, right padding 10, gap 8 | clear fill | hover: row hover fill. Focus: ring |
| 2 | arrow | `chevron-down` 12, token 35 | points down when open | closed: turned 90 degrees to point right |
| 3 | group icon | 16, optional | | |
| 4 | name | style 3, one line with an ellipsis | token 42 | hover, or a group with the open thread: sidebar text |
| 5 | linked item count | icon `git-pull-request-arrow` 12 and a number, gap 2, style 5, token 33 | only when the count is more than zero | |
| 6 | member count | style 5, token 33, centred in a box at least 12 wide | | on hover the count hides and a 24 x 24 `ellipsis` button shows, 4 from the right edge |

A thread in a group is indented by 20. A connector joins it to the header: a 1 point line in the sidebar text colour at opacity 20% (40% for the group of the open thread), 12 from the left, with a rounded elbow of radius 4 that meets the middle of the title line (`C/sidebar/SidebarThreadRow.tsx:1919-1938`).

**Project folder header.** Source: `C/sidebar/SidebarProjectFolderHeader.tsx:96-201`. T3 Code uses it when the list is grouped by project. Suture groups by folder, so this is the header for a folder.

| Order | Element | Geometry | Rest | Other states |
|---|---|---|---|---|
| 1 | row | 8 above (not for the first), 32 high, radius 8, side padding 10, gap 10 | clear | hover: row hover fill |
| 2 | project icon | 16: the monogram tile | | |
| 3 | name | style 3, sidebar text 90% | | |
| 4 | arrow | `chevron-down` 12, sidebar muted text | | closed: turned to the right |
| 5 | count | style 5, sidebar muted text | | hidden on hover, when the action button shows |

### 4.5 Thread row

Source: `C/sidebar/SidebarThreadRow.tsx:2166-2350` (card layout), `:595-609` (height), `:1299-1320` (surface), `:1648-1745` (items).

The row is a card with three lines. Layout in use: top line `projectIcon, projectName, spacer, time`. Middle line `title`. Bottom line `environment, spacer, terminals, subagents, pullRequest, issues, agents`.

**Card.** 2 clear above and 2 below, so 4 between cards. Radius 6. Inside padding: 10 at the sides, 8 at the top and the bottom. Height 78: 8 + 20 + 4 + 20 + 2 + 16 + 8.

| State | Fill | Text |
|---|---|---|
| rest | clear | sidebar text |
| hover | token 36 | sidebar text |
| open thread | token 37. Light: also the 1 point ring | sidebar text |
| selected | token 38. Light: also the ring | sidebar text |
| settled and not open | clear. Hover: token 36 | all text in token 33, until hover |
| unsent draft | warning 4%. Hover: warning 8% | sidebar text |
| focus | 2 point inside ring | |

**Top line.** 20 high, gap 6, centred.

| Order | Element | Details |
|---|---|---|
| 1 | project monogram tile | 16 x 16, radius 4. Fill: the project ink at 14%. One or two letters, mono, bold, 8.25 size in the 16 box, baseline at 10.8 from the top, centred. One letter is fitted to 6 wide, two letters to 12 wide (`C/ProjectMonogram.tsx:18-47`) |
| 2 | project name | style 5, token 33, one line with an ellipsis |
| 3 | spacer | takes the free width |
| 4 | time or status | at the right edge, 20 high. Time: style 5, token 33, for example "10m", "4h", "1d". Status: an icon 14 and a word in style 6, gap 4, in the status colour, then the duration |

Status values (`:728-805`):

| Status | Word | Icon | Colour |
|---|---|---|---|
| preparing | "Setting up" | `circle-dashed` | token 53 |
| working | "Working" | `circle-dashed` | token 53 |
| waiting | "Waiting" | `circle-dot-dashed` | muted text |
| approval | "Approval" | filled shield with an alert mark | token 48 |
| input | "Input" | filled circle with a question mark | token 54 |
| failed | "Failed" | filled circle with an alert mark | token 44 |
| done, not seen | "Done" | filled circle with a check | token 51 |
| limited | "Limited" | filled circle with an alert mark | token 48 |

On hover the time gives its place to the row controls, when the row has them.

**Middle line.** 4 above, 20 high. Title: style 3, sidebar text, one line with an ellipsis. A settled thread: weight 400 and sidebar text 75%, full on hover.

**Bottom line.** 2 above, at least 16 high, gap 6, style 5, token 33.

| Order | Element | Details |
|---|---|---|
| 1 | environment | icon `laptop` 14 in token 35, gap 6, then the machine name, one line with an ellipsis. It shrinks before the other items |
| 2 | spacer | takes the free width |
| 3 | terminals | a small status button, 12 icon |
| 4 | subagents | icon `bot` 14 in token 35 and a count, gap 4 |
| 5 | linked item badge | icon 12 and a text, gap 2, style 5 with equal-width digits. Colour by check state, for example emerald-300 at 90% (`#55d2a3`) dark and emerald-600 (`#009966`) light for passed checks (`C/pullRequest/pullRequestPresentation.tsx:234-249`). In the screenshot this is the green number |
| 6 | issues | icon `circle-dot` 12 and a key |
| 7 | provider badge | see below |

**Diff counts.** T3 Code has one diff count form (`C/chat/DiffStatLabel.tsx:41-68`): "+N" in token 55 and "-N" in token 56, mono, gap 4, numbers above 999 in the short form "1.2k". Recommended: Suture uses this form in place of item 5.

**Provider badge.** Source: `C/chat/ProviderInstanceIcon.tsx:136-176`, `packages/client-runtime/src/state/providerInstanceDisplay.ts:147-163`.

- The provider mark: 14 x 14 at opacity 60%.
- The initials tab, to the right of the mark: 12 high, side padding 2.5, radius 4, style 10, two capital letters.
- The tab overlaps the right edge of the mark by 4 and hangs 3 below it.
- A ring of 1.5 in the ground colour is around the tab.
- Tab fill and ink: with an account colour, that colour and its contrast ink. With no account colour, token 73 and the text colour.

### 4.6 Sections "Working" and "Settled", and the bottom bar

**Section header.** Source: `C/ui/collapsible-section-header.tsx:5-57`, `C/sidebar/SidebarListMarkers.tsx:113-147`, `C/Sidebar.tsx:4449-4515`.

| Order | Element | Details |
|---|---|---|
| 1 | row | 2 clear at each side, 32 high, radius 6, side padding 8, gap 8. Focus: 2 point inside ring at 70% |
| 2 | label | style 6, sidebar muted text. "Working" or "Settled" |
| 3 | filler | takes the free width |
| 4 | count | style 5 with equal-width digits, same colour |
| 5 | arrow | `chevron-down` 12. Open: down. Closed: turned to the right |

The "Working" header sits at the bottom of the list when the list is short (`C/Sidebar.tsx:4450`). Under the settled rows, a row "Show N more" has a `chevron-down` 16 (`C/Sidebar.tsx:4517-4547`).

**Bottom bar.** Source: `C/sidebar/SidebarChrome.tsx:222-388`, `C/ui/sidebar.tsx:823-832, 909-930`.

A row with padding 8 at the sides, 4 above and 8 below. Gap between buttons 4.

| Order | Element | Details |
|---|---|---|
| 1 | Settings | 32 x 32, radius 8, icon `settings` 16 in token 34. Hover: row hover fill and icon in sidebar text. A dot of 8 in the warning colour, with a 2 point ring of the sidebar ground, sits at the top right when a server fails |
| 2 | Pull requests | same, icon `git-pull-request-arrow` |
| 3 | Issues | same, icon `circle-dot` |
| 4 | Usage | same, icon `chart-no-axes-column` |
| 5 | Wrapped | same, icon `gift`. The dot is in the primary colour |
| 6 | update button | at the right end, icon `circle-arrow-up` |

### 4.7 Chat header

Source: `C/ChatView.tsx:4236-4262`, `C/chat/ChatHeader.tsx:300-491`, `C/WorkspaceBreadcrumb.tsx:11-73`, `C/chat/PanelLayoutControls.tsx:55-293`.

A row, 52 high, canvas fill, side padding 20. It has no bottom border. The row moves the window.

| Order | Element | Details |
|---|---|---|
| 1 | breadcrumb | takes the free width. Right padding 96, or 40 when the right panel is open. Gap between items 12 |
| 2 | project item | icon 14 (the monogram tile, or `folder-code`), gap 6, then the name in style 3, muted text. Hover: text colour. It does not shrink |
| 3 | separator | "/" in style 3, token 11 |
| 4 | thread title | style 3, text colour, one line with an ellipsis. Hover: an icon `pencil` 14 in muted text shows after it, gap 4. Tooltip: the full title |
| 5 | panel toggles | fixed at the top right of the window: 12 from the right edge, 52 high, gap 4. Each is the toggle of section 3.1 |

Panel toggles, left to right:

| Toggle | Icon | Shows | Tooltip |
|---|---|---|---|
| maximize panel | `maximize-2`, or `minimize-2` when on | only while the right panel is open | "Maximize panel" |
| thread details | `square-menu` | always | "Toggle thread details" |
| terminal | `panel-bottom` | always | "Toggle terminal drawer" |
| right panel | `panel-right` | always | "Toggle right panel" |

When the right panel is open, the three window-level toggles sit over the right end of the tab strip of the panel, and the thread details toggle sits at the right end of the chat header, 12 from the panel edge (`C/chat/PanelLayoutControls.tsx:210-224`).

### 4.8 Timeline rows

The list scrolls. Each row is inside the message column of section 3. Bottom padding by row kind (`C/chat/MessagesTimeline.tsx:2199-2221`): the "Worked for" row and the "Working" row 6, a message that the next message joins 4, a reply with no action row 8, tool rows 8, all other rows 16.

**User message bubble.** Source: `C/chat/TimelineUserMessageRow.tsx:1193-1245, 1125-1160, 1442-1443`.

| Order | Element | Details |
|---|---|---|
| 1 | bubble | at the right edge. Width: its text, at most 80% of the column. Radius 16. Fill token 21. Padding 12. Joined to a bubble above: top right radius 6. Joined to one below: bottom right radius 6 |
| 2 | text | style 1, token 22. Each typed line break is a line break |
| 3 | action row | 4 under the bubble, at the right, 4 from the edge. Hidden at rest. Shows in 200 ms on hover of the row. Gap 8 |
| 3a | time | style 5, muted text |
| 3b | "Edit from here" button | size `xs` (24 high), variant `ghost`, icon `pencil` 12, tooltip "Edit from here". This is the revert control: its component is `RevertUserMessageButton` (`:1490-1520`) |
| 3c | copy button | size `xs`, variant `ghost-muted`, icon `copy` 12. After a copy: `check` 12 in the primary colour |

**Assistant Markdown text.** Source: `C/chat/TimelineAssistantRows.tsx:59`, `C/ChatMarkdown.tsx:2751-2755`, `css:2157-2660`. No bubble. Padding 4 at the sides and 2 above and below. Style 1 in token 7.

| Element | Details | Source |
|---|---|---|
| paragraph, list, quote, code block, table | 10.4 above and below. The first block has no top margin, the last no bottom margin | css:2159-2176 |
| headings | 20 above, 8 below, text colour, styles 13 to 16 | css:2178-2210 |
| lists | indent 20. Markers: disc, then circle, then square. Numbers with equal-width digits. 4 between items | css:2212-2312 |
| bold | weight 700 | css:2478 |
| link | token 53, no underline. Hover: a dotted underline, dots of 1.5 at a pitch of 4 | css:2374-2395 |
| quote | a 2 point bar at the left in the text colour at 35%, text indent 12.8 | css:2397-2401 |
| rule | 1 point. Dark: muted text colour. Light: border colour | css:2407-2412 |
| inline code | style 18, fill token 27, radius 4, padding 1.4 above and below and 4.9 at the sides, text colour | css:2462-2471 |
| code block | radius 8. Fill token 26. Border 1: clear (dark), border 70% (light). Header line: style 20 in the text colour at 72%, with copy and wrap buttons of icon 12. Code: style 19, padding 12.8 above and below and 14.4 at the sides | C/chat/MarkdownCodeBlock.tsx:69-81, 205-253. css:2482-2521 |
| table | full width. Cells: padding 7.2 above and below, 12 at the sides, first column with no left padding. Head: weight 600, padding 8.8 above and below. A 1 point line under each row in the border colour at 60% | css:2595-2637 |

**"Worked for 17s" row.** Source: `C/chat/MessagesTimeline.tsx:2436-2460`, `C/chat/TimelineWorkGroupRows.tsx:363-399`.

| Order | Element | Details |
|---|---|---|
| 1 | row | padding 4 above and 8 below. A 1 point line under it in the border colour at 60% (`#0c0c0c` dark, `#eeeef0` light) |
| 2 | button | side padding 4, radius 6, gap 4. Text "Worked for 17s" in style 1, muted text, equal-width digits. Hover: text colour. Focus: ring at 70% |
| 3 | arrow | directly after the text. Closed: `chevron-right` 14. Open: `chevron-down` 14 |
| 4 | time | at the right edge, style 5, muted text. Only on hover of the row |

While a turn runs, the row reads "Working for 12s" with the same line under it, 24 high, and no arrow (`C/chat/TimelineWorkGroupRows.tsx:404-449`). A soft band of the text colour moves over the text in 2.2 s (`css:749-807`).

**Tool and work rows.** Source: `C/chat/WorkLog.tsx:39-216`, `C/chat/TimelineWorkGroupRows.tsx:630-690, 822-852`.

| Order | Element | Details |
|---|---|---|
| 1 | row | radius 6, padding 2 at the sides, 2 above and below (0 inside a group). At least 24 high. Gap 6. With a body, a click opens it |
| 2 | icon box | 24 x 24, the icon centred |
| 3 | icon | 16, stroke 2, token 11. A failed tool: token 46 |
| 4 | label | style 1, token 10, one line with an ellipsis |
| 5 | time | at the right edge, style 5, muted text, only on hover |
| 6 | failure mark | icon `x` 12 in token 46, after the label |

Rows of an open group are indented by 16 and are at least 28 high. The list of a group is at most 288 high, then it scrolls. The open body of a row is indented by 28, has padding 4 above and below, and is at most 384 high.

Tool icons (`C/chat/TimelineToolActivityIcon.tsx:9-25, 213-252`): command `terminal`, several tools `hammer`, one tool `wrench`, edit `square-pen`, read `eye`, search `search`, web `globe`, thinking `brain`, agent `bot`, plan `list-todo`, message `message-circle`, code `code-xml`, done `check`, failed `circle-alert`, fast `zap`.

**Action row under a reply.** Source: `C/chat/TimelineAssistantRows.tsx:268-327, 360-377`, `C/chat/MessageCopyButton.tsx:40-61`.

6 under the text. Gap 8. Hidden at rest and shown in 200 ms on hover of the reply. The row of the last reply always shows.

| Order | Element | Details |
|---|---|---|
| 1 | copy | size `xs` (24 high, side padding 7), variant `ghost-muted`, icon `copy` 12. After a copy: `check` 12 in the primary colour. Tooltip "Copy message" |
| 2 | fork | same, icon `git-fork` 12 |
| 3 | reply | same, icon `reply` 12. Tooltip "Reply to this response". The task text names this button "revert". The source name is reply |
| 4 | time | style 5, muted text, equal-width digits, for example "12:55 pm". Not while the reply streams |

**Approval request.** Source: `C/chat/TimelinePendingApprovalRow.tsx:46-118`, `C/chat/ComposerPendingApprovalActions.tsx:80-135`.

| Order | Element | Details |
|---|---|---|
| 1 | card | 6 above and below. Radius 12. Border 1 in the border colour at 60%. Fill token 3. Padding 12. Gap 10 between parts. Base text style 5 |
| 2 | icon | `shield` 16 in token 47, 2 lower than the text top |
| 3 | title | style 3, text colour. The app name follows in style 5, muted text |
| 4 | detail box | radius 8, border 1 in the border colour, canvas fill, padding 10 at the sides and 8 above and below. The command in mono, text colour |
| 5 | reason | style 5, muted text |
| 6 | buttons | at the right, gap 8. Size `sm` with wrapping text. Accept: variant `default`. Others: variant `outline`. A `triangle-alert` 12 marks a risky choice. More choices: an `icon-sm` `outline` button with `ellipsis` |

**Error rows.**

| Row | Details | Source |
|---|---|---|
| failed turn banner | Width: its text, at most 768 and the column minus 32. 12 above. Radius 12, border 1 in the error colour at 32%, fill token 45, padding 14 at the sides and 12 above and below. Icon `circle-alert` 16 in token 43. Title in style 3 and text in style 2, token 44, the text at 80%. A dismiss button: `icon-xs`, `ghost`, icon `x` | C/chat/ThreadErrorBanner.tsx:104-143. C/ui/alert.tsx:6-27 |
| failed step in the work log | a tool row with icon `circle-alert` 16 and its label in token 43 | C/chat/MessagesTimeline.tsx:2342-2357 |
| message not sent | the words "Not sent" in token 43, style 5, under the bubble | C/chat/TimelineUserMessageRow.tsx:1460 |

### 4.9 Status row above the composer

Source: `C/chat/ThreadNow.tsx:48-112`, `C/chat/ThreadActivityBanners.tsx:274-384`, `C/chat/ThreadStatusLine.tsx:19-31`.

A row at the end of the timeline, inside the message column. Side padding 4, 8 below, gap 6, items on one text baseline. Style 5, muted text. It fades in over 150 ms.

| Order | Element | Details |
|---|---|---|
| 1 | icon | in a 14 x 14 box. Agents: `circle-dashed`. Commands only: `terminal`. Waits for the user: a user mark in token 53 |
| 2 | title | "Waiting · Task name" or "Running · Task name". One line with an ellipsis |
| 3 | description | optional, 2 after the title, muted text at 60% (dark) or 80% (light) |
| 4 | actions | 6 after the text, gap 10 |
| 4a | elapsed time | equal-width digits, for example "1h 6m 35s" |
| 4b | "Details" | an inline action: style 6, text colour. Hover: underline, 2 under the text. Open: the word is "Hide" |
| 4c | "Stop" | same. Disabled: opacity 64%. While it stops: "Stopping..." |

### 4.10 Composer

Source: `C/chat/ChatComposer.tsx:5227-5245, 5339-5345, 5567-5650`, `C/chat/ComposerSurface.tsx:5-63`, `C/ComposerPromptEditorTiptap.tsx:1591, 2785-2821`.

The composer is at the bottom of the chat column, 8 under the timeline, 20 above the window edge (`C/ChatView.tsx:4484, 4823`). Its width is the message column.

| Order | Element | Details |
|---|---|---|
| 1 | card | radius 16. Fill token 64. Outline token 65. Dark: top highlight token 66. Light: the composer shadow |
| 2 | text area | padding: 16 at the sides, 16 above, 8 below. Style 1, text colour. Height: two lines (46) at least. It grows to 200, then it scrolls |
| 3 | placeholder | style 1, token 9. Text: "Ask anything. @ files, $ skills, / commands" (`apps/web/src/composerPlaceholder.ts:3`) |
| 4 | ghost suggestion | the suggested prompt takes the place of the placeholder, in the same style and colour |
| 5 | Tab chip | 8 after the suggestion, 1 higher than the line centre. 20 high, at least 20 wide, radius 4, side padding 6, style 6 in muted text. Border 1 in token 71, and 2 at the bottom edge. Text "⇥ Tab" (`C/chat/ChatComposer.tsx:5484-5499`, `C/ui/kbd.tsx:14-20`) |
| 6 | footer row | padding 8 at the sides and 8 below. Items centred |
| 7 | attach button | at the left. `icon-sm`, variant `ghost`, icon `paperclip` 16, 1 lower than centre. 8 after it (`C/chat/ComposerAttachmentStrip.tsx:877-886`) |
| 8 | model picker | at the right group. 28 high, side padding 8, gap 6, radius 8. Rest: clear fill. Hover and open: accent fill, text colour. Focus: ring (`C/chat/ComposerControl.tsx:10-17`) |
| 8a | provider mark | 16 x 16, with the initials tab of section 4.5 (12 high, style 10). The ring colour is the input colour |
| 8b | model name | style 3 in the text colour at 80%, at most 224 wide, with an ellipsis |
| 8c | effort label | muted text, style 2, for example "High". 2 closer to the name than the gap. Hover: text colour (`C/chat/ComposerModelEffort.tsx:155-166`) |
| 9 | microphone button | 8 after the picker. `icon-sm`, variant `ghost`, icon `mic` 16. While it records: variant `secondary` and a stop glyph (`C/chat/ComposerSpeechButton.tsx:141-168`) |
| 10 | send button | 8 after the microphone. A circle of 32. See below |

**Send button** (`C/chat/ComposerPrimaryActions.tsx:509-562`).

| State | Look |
|---|---|
| rest | fill token 23, white glyph, shadow xs in the fill colour at 24%, control highlight. With the star field: the art of section 4.1 in the circle |
| hover | fill token 24, scale 1.05 |
| pressed | control pressed shadow, no outer shadow |
| disabled (no text) | fill: text colour at 12% (`#1d1d1d` dark, `#e1e1e1` light). Glyph: muted text. No shadow |
| busy | a spinner of 14 |

Glyphs: send is an arrow up in a 14 box: `M7 11.5V2.5M7 2.5L3 6.5M7 2.5L11 6.5`, stroke 1.8, round. While a turn runs and there is text: `corner-up-right` 16 to steer, `list-plus` 16 to queue. Edit of a queued prompt: `check` 16. Resume: `play` 16, filled.

**Stop button** (`C/chat/ComposerPrimaryActions.tsx:164-208`). It takes the place of the send button while a turn runs and the text area is empty. A circle of 32, fill token 59, shadow xs in the error colour at 24%, control highlight. Glyph: a white square of 8 with radius 1.5 in a 12 box. Hover: fill token 43. Disabled and during a stop: opacity 64%.

### 4.11 Right panel

Source: `C/RightPanelTabs.tsx:1284-1300, 1762-2010`, `C/ui/panel-tab-close-button.tsx:19-30`, `C/chat/SideThreadPane.tsx:76-125, 420-480`, `C/chat/LinkedThreadPane.tsx:46, 192`.

The panel is at the right of the chat column, canvas fill, with a 1 point left border.

**Tab strip.** 52 high. Left padding 8. Right padding 112, which keeps room for the window toggles. Gap 4. The strip moves the window.

| Order | Element | Details |
|---|---|---|
| 1 | tab | 24 high, at most 144 wide, radius 6, left padding 6, right padding 8, gap 2. Label in style 5, one line with an ellipsis |
| 1a | tab states | Rest: muted text. Hover: accent 60% fill, text colour. Current: accent fill, text colour. Selected with others: primary 15% fill and a 1 point inside ring of primary 50% |
| 1b | tab icon | 12, at the left. By kind: thread `bot`, chat `messages-square`, diff `file-diff`, files `files`, terminal `square-terminal`, web `earth`. A running thread has a dot of 6 at the top right of the icon |
| 1c | close | on hover of the tab, the icon gives its place to a 16 x 16 button with `x` 12, radius 4, hover fill muted |
| 2 | add | `icon-xs`, variant `ghost-muted`, icon `plus` 14. Tooltip "Add panel surface" |
| 3 | scroll left, scroll right | only when the tabs do not fit. `icon-xs`, variant `ghost`, icons `chevron-left` and `chevron-right` 14, gap 2. Disabled at each end |
| 4 | window toggles | section 4.7 |

**Panel header** of a thread in the panel. 36 high. A 1 point line under it in the border colour at 60%. Left padding 8, right padding 6, gap 6.

| Order | Element | Details |
|---|---|---|
| 1 | back | `icon-xs`, `ghost-muted`, icon `arrow-left` 14. Tooltip "Back to subagents" |
| 2 | provider mark | the mark of the agent in a 16 high box. A status dot of 8 with a 2 point border in the card colour sits at its lower right. Dot fill: token 52 while it runs or waits, token 43 after a failure, token 50 when done, else muted text at 45% (`C/chat/ThreadRelationshipIcon.tsx:78-110`) |
| 3 | title | style 6, text colour, one line with an ellipsis, takes the free width |
| 4 | status | style 8, muted text, gap 4, equal-width digits. The word, for example "Running", is in token 52 while it runs and in token 43 after a failure. Then "·" and the elapsed time, for example "1h 06m" |
| 5 | stop | `icon-xs`, `ghost-muted`, icon `square` 12, filled, in token 43. During a stop: a spinner of 12 |
| 6 | open | `icon-xs`, `ghost-muted`, icon `arrow-up-right` 14. Tooltip "Open in main view" |
| 7 | close | `icon-xs`, `ghost-muted`, icon `x` 14 |

**Body.** The same timeline as section 4.8, with the same 48 gutters and the 736 maximum width.

**Composer of the panel.** The same composer as section 4.10. 8 above it, 20 under it. Placeholder: the same text. While the thread runs, its round button is the stop button.

### 4.12 Menus, popovers and tooltips

| Item | Details | Source |
|---|---|---|
| menu surface | radius 8, fill token 67, border token 68, the menu shadow, blur of the ground. At least 160 wide. Inside padding 4. Opens 4 from its button | C/ui/menu.tsx:33, 66-80 |
| menu item | at least 28 high, radius 4, side padding 8, padding 4 above and below, gap 8, style 2 in the text colour. Icon 16 in muted text at opacity 80%. Current item: accent fill. Disabled: opacity 64%. A destructive item: token 44 | C/ui/menu.tsx:155-156 |
| menu group label | padding 8 at the sides and 6 above and below, style 6, muted text | C/ui/menu.tsx:313-316 |
| menu separator | 1 high, border colour, 8 clear at the sides and 4 above and below | C/ui/menu.tsx:327 |
| menu shortcut | at the right end, style 23, token 10 | C/ui/menu.tsx:337-340 |
| menu check | `check` 14 | C/ui/menu.tsx:299 |
| popover surface | the same surface as a menu. Padding: 16 (default), or 12 at the sides and 8 above and below (compact), or 0. Widths: 256, 320 or 384 | C/ui/popover.tsx:31-42, 159-170 |
| tooltip | radius 6, fill token 69, border token 70, the tooltip shadow. Padding 8 at the sides and 4 above and below. Style 7 in the text colour. At most 320 wide. 4 from its control. It opens and closes with a scale from 98% and a fade | C/ui/tooltip.tsx:188-250 |

### 4.13 Scroll bars

| Place | Look | Source |
|---|---|---|
| message list, code blocks, panels | 6 wide, radius 3, thumb token 28, hover token 29, clear track | css:124, 2140-2155 |
| lists with the overlay kind | thumb 6 wide in a capsule shape, 4 clear above and below, 1 from the edge. Hidden at rest. It shows on scroll and on hover, and hides 300 ms after | C/ui/scroll-area.tsx:108-125 |
| sidebar thread list | no scroll bar. Fades of 12 at the top and the bottom | C/ui/sidebar.tsx:849-855 |

## 5. Icons

### 5.1 Names

All icons are from `lucide-react` 0.564 (`apps/web/package.json:68`). Names are the lucide file names.

| Place | Icons |
|---|---|
| sidebar header | `panel-left-close`, `panel-left`, `arrow-left`, `arrow-right` |
| search row | `search`, `x`, `list-filter`, `square-pen` |
| group headers | `chevron-down`, `git-pull-request-arrow`, `ellipsis`, `folder-code` |
| thread row | `circle-dashed`, `circle-dot-dashed`, `laptop`, `bot`, `git-pull-request-arrow`, `circle-dot`, `pin`, `git-branch`, `alarm-clock` |
| thread row, filled status marks | built from `circle`, `shield` and `user` with a cut-out glyph (`C/Icons.tsx:587-680`) |
| sections and bottom bar | `chevron-down`, `settings`, `git-pull-request-arrow`, `circle-dot`, `chart-no-axes-column`, `gift`, `circle-arrow-up` |
| chat header | `folder-code`, `pencil`, `square-menu`, `panel-bottom`, `panel-right`, `maximize-2`, `minimize-2` |
| timeline | `chevron-right`, `chevron-down`, `copy`, `check`, `git-fork`, `reply`, `pencil`, `terminal`, `hammer`, `wrench`, `square-pen`, `eye`, `search`, `globe`, `brain`, `bot`, `list-todo`, `message-circle`, `code-xml`, `zap`, `x`, `circle-alert`, `shield`, `triangle-alert`, `ellipsis`, `wrap-text` |
| status row | `circle-dashed`, `terminal` |
| composer | `paperclip`, `mic`, `corner-up-right`, `list-plus`, `check`, `play` |
| right panel | `plus`, `chevron-left`, `chevron-right`, `x`, `bot`, `messages-square`, `file-diff`, `files`, `square-terminal`, `earth`, `arrow-left`, `arrow-up-right`, `square` |

The send arrow and the stop square are not lucide icons. Their shapes are in section 4.10.

The source imports some icons by an older name: `Code2Icon` is the file `code-xml`, `Globe2` is `earth`, `TerminalSquare` is `square-terminal`, `ArrowUpCircleIcon` is `circle-arrow-up`. Check each file name in the package, because the package is not in the reference checkout.

### 5.2 How Suture drew icons before package 1

Package 1 replaced what this section says. Section 10.7 has the names of now.

`app/window.blood:63-65` has one function, `icon`. It calls `v.system_symbol` with an SF Symbol name, a box size, a glyph size of 82% of the box and weight 1. `pkg/diffview/draw.blood:94-96, 164` does the same. The running mark is an arc on a canvas (`app/window.blood:68-76`). SF Symbols have other shapes and other stroke weights than lucide icons, so they cannot match.

### 5.3 What a builder must do

Package 1 did these steps. It tested draw path A and draw path B on one screenshot at 12, 14 and 16 points at display scale 2. The two gave the same pixels to the eye, and it kept path B: an icon then takes each color with no picture for each color, it follows the display scale with no new upload, and `icon` needs no state. The commands of path B are in `app/icons.blood` beside the SVG text, and a test draws both forms of each icon and compares them.

1. Put the lucide SVG source of each icon of section 5.1 in the repository, for example as text constants in a new file `app/icons.blood`. The source is the package `lucide-static` at version 0.564.0. Its license is ISC. Add the license text to a `NOTICE.md` file. The files are not in the reference checkout (see section 9).
2. Each lucide file has a 24 unit box, no fill, stroke width 2, round caps and round joins. Change the stroke width to 1.75 at draw time. Tool row icons keep 2.
3. Draw path A, the recommended one. Rasterise with `B/svg`: `svg.render(doc, w, h)` gives straight RGBA pixels. It reads `path`, `circle`, `rect`, `line`, `polyline`, round caps and round joins (`B/svg/README.md`, table "Supported vs Missing"). Render at the point size times the display scale. Give the pixels to `Window.upload_image` (`B/ui/window/shell.blood:860`) and draw with `View.image` (`B/ui/view.blood:3174`). An image has no tint (`B/ui/gpu/encode.blood:861-875`). So write the ink colour into the SVG text before the render, and keep one image for each name, size and colour. A hover colour is a second image.
4. Draw path B, the fallback. Read the path data with `svg.parse_path_d` (`B/svg/path.blood:280`) into move, line and curve commands. Draw them on a `v.canvas` with `Ctx.line`, `Ctx.cubic_bezier` and `Ctx.arc` (`B/ui/canvas.blood:320-514`), stroke width `1.75 * size / 24`, caps `ui.CAP_ROUND`. A canvas takes 256 strokes (`B/ui/canvas.blood:120`). Use an opaque ink, because the ends of the strokes overlap.
5. Keep the function `icon(v, key, name, size, color)` in `app/window.blood` as the one entry point, with lucide names. All other files call it.
6. The filled status marks use a mask in T3 Code. `B/svg` has no mask. Draw the filled shape, then the glyph on top with stroke 2.5 in the ground colour of the row.

## 6. Blood `ui` limits

| Effect | Can `ui` draw it | Evidence | Substitute |
|---|---|---|---|
| linear gradient, 2 stops, across or down | yes | `Style.gradient`, `ui.Gradient { from, to, vertical }` (`B/ui/abi.blood:146-151`, `B/ui/style.blood:370-371`) | none needed |
| linear gradient, more stops or at an angle | partly | canvas triangles have one colour for each corner (`B/ui/canvas.blood:217`), at most 128 for each canvas (`B/ui/canvas.blood:101`) | a strip of triangles, or an image made in code |
| radial gradient | no | no field in `Style`. `B/svg` lists `radialGradient` as missing | compute the pixels in code and upload an image |
| images | yes | `Window.upload_image(rgba, w, h)` (`B/ui/window/shell.blood:860`), `View.image` (`B/ui/view.blood:3174`). PNG read in `B/image` | none needed. No tint |
| blur of an element | no | no field in `Style`. `B/svg` lists filters as missing | compute the blur in code for the star field clouds |
| blur of the ground behind an element | only for overlay boxes on the Mac | `Style.frost` (`B/ui/style.blood:347-349`, `B/ui/gpu/encode.blood:972`) | composer: the flat colour of token 64. Menus: `frost`, or the flat colour of token 67 |
| shadows | one kind | `shadow_blur`, `shadow_dy`, `shadow_alpha` (`B/ui/style.blood:300-302`, `B/ui/gpu/encode.blood:512-514`). Black only, offset down only, no spread | use the nearest blur and alpha. A coloured shadow becomes black at the same alpha |
| inside shadows (control highlight) | no | no field | a 1 point line at the top inside edge, or leave it out |
| rounded rectangle with a border | yes | `radius`, `radii`, `corners`, `border_w`, `border` (`B/ui/style.blood:256-282`) | none needed |
| alpha | yes | `ui.Color.from_rgb(rgb, a)`, `Style.opacity`, `ui.Color.over_srgb` | none needed |
| font weights 400, 500, 600, 700 | yes | `FACE_REGULAR`, `FACE_MEDIUM`, `FACE_SEMIBOLD`, `FACE_BOLD` (`B/ui/abi.blood:263-270`, `B/ui/mac/metal_mac.m:921-942`) | none needed. No weights between these |
| letter spacing | not on the Mac | `Font.letter_spacing` is for Android (`B/ui/style.blood:646-647`, `B/ui/README.md:287`). `metal_mac.m` sets no kerning | leave it out. The brand text is 2 points wider, the menu shortcut is tighter |
| equal-width digits | not on the Mac | `Font.tabular_digits` is for Android (`B/ui/style.blood:644-645`) | accept the default digits of the system face |
| ellipsis at the end of one line | yes | `CTLineCreateTruncatedLine` with end truncation (`B/ui/mac/metal_mac.m:3954-3964, 4480`). Use `v.text_box` with a fixed height | none needed |
| ellipsis in the middle, and after two lines | no | not in the Mac host | end ellipsis on one line |
| hover states | yes | `hover_bg`, `hover_color`, `hover_border`, `hover_opacity`, `inherit_hover` (`B/ui/style.blood:381-442`), `View.is_hovered`, `View.hover_within` (`B/ui/view.blood:241-251`) | none needed |
| scale on hover and press | no | `Style.scale` exists, with no hover form | leave it out |
| tooltips | yes | `ui.kit.tooltip` (`B/ui/kit/feedback.blood:192`), `tooltip_with` and `TooltipState` (`B/ui/kit/tooltip.blood:48-142`) | none needed |
| overlay menus and popovers | yes | `ui.kit.popover` (`B/ui/kit/popover.blood:119`), `ui.kit.menu` (`B/ui/kit/menu.blood:32-133`), `Style.overlay`, `Style.blocks_input` | none needed |
| overlay scroll bars | no, only in the terminal | `v.scroll` draws none. The terminal has its own (`B/ui/terminal/render.blood:2148-2398`) | draw a 6 point thumb in an overlay box. Offset from `Scene.scroll_of(id)` (`B/ui/step.blood:496`). The app must know the content height |
| clipping | yes | `Style.clip_children` with radii (`B/ui/style.blood:340-342`), `Ctx.set_clip` (`B/ui/canvas.blood:165`) | none needed |
| fade at the top of a scroll list | yes | `Style.scroll_fade_top` (`B/ui/style.blood:358-361`), in use at `app/chat.blood:128` | none needed |
| fade at the bottom of a scroll list, and masks | no | no field | a 2 stop gradient box in the ground colour over the edge |
| dashed lines | yes | `StrokeStyle.dash_period`, `dash_duty` (`B/ui/canvas.blood:74-84`) | none needed |
| moving text band ("Working for") | no | no text mask | static text, or an opacity pulse |
| grayscale and brightness | no | no field | leave it out |
| SVG shapes | yes, as pixels | `B/svg` | section 5.3 |

### 6.1 Star field in Suture

No one `ui` call draws the star field. Build it once as pixels, in a new file `app/stage.blood`:

Package 1 did this. The picture is as wide as the sidebar needs, in steps of 128 points, and the box of `draw_stage` cuts it to the sidebar width. So a drag of the resize strip makes a new picture only at each step.

1. Make an RGBA buffer of the sidebar width by 80 points, times the display scale.
2. For each pixel, compute layers 1 to 4 of section 4.1 in code: the mirrored sky gradient, the glow ellipse, the star dots and sparkles, and the two clouds. For the clouds, fill the shapes into a second buffer and apply a Gaussian blur of 4 units (3.33 points).
3. Apply layer 5: mix the cover colour, then multiply the alpha by the mask.
4. Upload with `Window.upload_image`. Make a new image when the sidebar width, the display scale or the appearance changes. Use `replace_image` for that.
5. Draw it with `View.image` as the first child of the sidebar, in a stack under the header row.

## 7. Gap table

Marks for each T3 Code control:

- **has** means Suture has this function.
- **small** means the function is small to add. The row says what it needs.
- **none** means Suture has no such function.

| Region | Suture draws now | T3 Code draws | Change | Controls |
|---|---|---|---|---|
| sidebar ground | fixed width 256, black, 1 point rule at the right | width 256, drag to resize from 208, rule 1 | add the resize strip and keep the rule | resize: **small**, needs a drag handler and a saved width. Collapse: **small**, needs one flag and a key |
| star field | none | section 4.1 | add `app/stage.blood` | no control |
| sidebar header | the text "Suture", centred in the row, no control | toggle, brand text, back, forward, on the star field | new row | sidebar toggle: **small** (see above). Back and forward: **small**, need a list of visited threads in `App` |
| rows under the header | "New thread ⌘N" and "Open folder ⌘O", 32 high each | one search row with two icon buttons | replace both rows by the search row | search: **small**, needs a query field in `App` and a title filter. Filter button: **none** (project scope menu). New thread: **has** (`Msg.NewThread`). Open folder: **has** in Suture, with no place in T3 Code. Put it in the menu of the filter button, as "Add project" is in T3 Code |
| group header | folder icon, name, count, plus button, 32 high | section 4.4 | draw the project folder header with the monogram tile and the arrow. Move the plus button to the hover action | collapse: **has** (`Msg.ToggleGroup`). New thread in folder: **has** (`Msg.NewThreadIn`). Group menu: **none** |
| thread row | one line of 32: status mark, title, agent name, delete on the selected row | a card of 78 with three lines | new card. Top: monogram, folder name, time or status. Middle: title. Bottom: machine line, diff counts, provider badge | open thread: **has**. Time: **small**, needs a time of the last event on `Thread`. Status word: **has** (`thread_mark`). Environment line: **small**, show the folder path or the worktree name, because Suture has one machine. Diff counts: **small**, needs the counts of the last diff for each thread. Provider badge: **has** (agent of the thread). Terminals, subagents, pull request, issues: **none**. Delete: **has** in Suture. T3 Code has it in a context menu. Keep it as a hover action in the time slot |
| sections | none. All threads are in their folder | "Working" and "Settled" with counts | add two section headers | "Working": **small**, a filter on the run state. "Settled": **none**, Suture has no settled state. Settle a thread: **none** |
| bottom bar | "Light theme ⇧⌘L" row | five icon buttons and an update button | a row of icon buttons | Settings: **none**. Pull requests: **none**. Issues: **none**. Usage: **none**. Wrapped: **none**. Update: **none**. Theme switch: **has** in Suture. T3 Code has it on the Settings page. Put it in this bar as an icon button (`sun` or `moon`) |
| chat header | title, agent chip, model, folder path, "Terminal ⌘J" and "Changes ⌘D" buttons with borders | breadcrumb and icon toggles | breadcrumb "Folder / Title". Move the agent to the composer. Drop the model and the path | breadcrumb project: **has** (folder name). Rename by click: **none**. Thread details toggle: **none**. Terminal toggle: **has** (`Msg.ToggleTerminal`). Right panel toggle: **has** (`Msg.ToggleChanges`). Maximize: **small**, the panel can cover the chat column now |
| user bubble | bubble at the right, radius 16, 80% | the same, with an action row on hover | add the action row. Check padding 12 | copy: **small**. "Edit from here" (revert): **none**. Time: **small**, needs a time on `Message` |
| reply text | Markdown by `pkg/mdview` | section 4.8 | check each number of the table against `pkg/mdview/theme.blood` | links: **has** |
| "Worked for" row | none. Tool cards show always | one row that folds the work of a turn | add the row and a fold state for each turn | fold: **small**, needs the turn length and a set of open turns in `App` |
| tool rows | check mark, tool name, argument, arrow at the right, body as a card | icon, label, time on hover | new row look. Icon by tool kind in place of the check mark. Remove the right arrow | open and close: **has**. Time: **small** |
| action row | one copy icon | copy, fork, reply, time | new row | copy: **has**. Fork: **none**. Reply: **none**. Time: **small** |
| approval | a bar above the composer with Deny and Allow | a card in the timeline with a detail box and buttons | move it into the timeline with the card look | allow and deny: **has**. More choices: **none** |
| error rows | a banner at the end of the list, and a line for a stopped turn | section 4.8 | restyle to the error tokens | dismiss: **small** |
| status row | one notice line above the composer | "Waiting", task, time, Details, Stop | new row from the run state | elapsed time: **small**, needs the start time of the turn. Stop: **has**. Details: **none**. Task name: **none**, show the state word only |
| composer | card, placeholder "Ask anything", agent picker at the left, key hint text, round send button | section 4.10 | new footer order: attach, then at the right the picker, microphone, send. New placeholder text. Remove the key hint text | text area: **has**. Ghost suggestion and Tab chip: **none**. Attach: **none**. Model picker: **has** as an agent picker. Model name: **small**, Suture shows "default model". Effort: **none**. Microphone: **none**. Send and stop: **has**. Steer and queue glyphs: **has** |
| queue | dashed bubbles above the composer | not in this file | keep the Suture look with the new tokens | **has** |
| right panel | the Changes panel with a diff view, opened by a button | tab strip, panel header, body, composer | add the tab strip with the tabs "Changes" and "Terminal" as the kinds that Suture has | tabs: **small**, one tab for each open kind. Add: **none**. Thread in the panel with its header and composer: **none**. Close: **has** |
| terminal | a panel under the chat column | a drawer under the chat column | restyle only | **has** |
| menus | the agent choices as a row of pills above the composer | overlay menu | draw the choices in an overlay with the menu look | **has** |
| tooltips | none | on each icon button | add with `tooltip_with` | **small**, one hover state |
| scroll bars | none | 6 point thumb | add the thumb to the message list | **small** |

Controls with no function in Suture, in one list: filter button (project scope), group menu, terminals mark, subagents mark, linked item badge, issues mark, settle and the "Settled" section, Settings, Pull requests, Issues, Usage, Wrapped, update button, rename in the header, thread details toggle, "Edit from here" (revert), fork, reply, more approval choices, Details, task name, ghost suggestion with the Tab chip, attach, effort label, microphone, add panel surface, thread in the right panel with its header and composer.

Recommendation for these: draw the control only where an empty place would change the composition. That is the bottom bar and the composer footer. The owner decides which of them to draw as disabled.

## 8. Work packages

Each package has its own files. Package 1 goes first. Packages 2, 3 and 4 then run at the same time.

Rule for shared state: `app/state.blood`, `app/main.blood` and `pkg/model` belong to package 1. Package 1 adds every new `Msg` case and every new `App` field of this file before the others start. A later package that needs one more asks the orchestrator.

New state that package 1 adds: sidebar width and collapsed flag, search query, the list of visited threads with a position, the set of folded turns, the hover state for tooltips, the open menu, the active tab of the right panel. New data on the model: a time on `Message`, the start time of a turn, a time of the last event on `Thread`, the diff counts of a thread.

### Package 1: tokens, icons, shared parts

| Field | Value |
|---|---|
| Files | `app/theme.blood`, `app/window.blood`, `app/state.blood`, `app/main.blood`, `app/demo.blood`, `app/play.blood`, `pkg/model/*`, `pkg/store/*`. New: `app/icons.blood`, `app/stage.blood`, `app/overlay.blood`, `NOTICE.md` |
| Work | The palette of section 1 as fields of `Palette`, with the sidebar scope. The text styles of section 2. The numbers of section 3. The button and toggle helpers of section 3.1. `icon` with lucide names. The star field image. Helpers for tooltip, menu, popover and scroll bar thumb. The new state and messages |
| Agent effort | M |
| Gate | The lucide SVG files must come into the checkout (one download of `lucide-static` 0.564.0). The owner decides which controls with no function show as disabled |
| Risk | Medium. A change of `Palette` field names breaks each draw file until its package lands |
| Undo | Minutes. One commit to revert |
| Proof | `build/shots/look-1-icons-dark.png` and `-light.png`: a sheet of each icon at 12, 14 and 16 beside its name. `build/shots/look-1-stage.png`: the star field at widths 208, 256 and 400. `build/shots/look-1-tokens-dark.png` and `-light.png`: a sheet of each colour token with its number |

### Package 2: sidebar

| Field | Value |
|---|---|
| Files | `app/sidebar.blood`. New: `app/sidebar_row.blood` |
| Work | Sections 4.2 to 4.6: header on the star field, search row, group headers, thread card, section headers, bottom bar, resize strip |
| Agent effort | S |
| Gate | Package 1 |
| Risk | Low |
| Undo | Minutes |
| Proof | `build/shots/look-2-sidebar-dark.png` and `-light.png` with these rows in view: a working thread, a waiting thread, a failed thread, the open thread, a hovered row. `build/shots/look-2-sidebar-narrow.png` at width 208. Compare with the left 256 points of the T3 Code screenshot |

### Package 3: chat header and timeline

| Field | Value |
|---|---|
| Files | `app/chat.blood`, `app/md.blood`, `pkg/mdview/*` |
| Work | Sections 4.7, 4.8 and 4.9: breadcrumb and toggles, user bubble with its action row, reply text numbers, the "Worked for" row, tool rows, the action row, the approval card, error rows, the status row, the scroll bar of the list |
| Agent effort | M |
| Gate | Package 1 |
| Risk | Medium. The approval card moves from the composer to the timeline, so the allow and deny path changes place |
| Undo | Minutes |
| Proof | `build/shots/look-3-chat-dark.png` and `-light.png` with a reply that has a heading, a list, inline code, a code block and a table. `build/shots/look-3-work.png` with a folded turn, an open turn and a failed tool. `build/shots/look-3-approval.png`. `build/shots/look-3-status.png` with a running turn |

### Package 4: composer, right panel, terminal

| Field | Value |
|---|---|
| Files | `app/composer_view.blood`, `app/queue_view.blood`, `app/changes.blood`, `app/terminal.blood`, `pkg/diffview/*`, `pkg/termview/*` |
| Work | Sections 4.10 and 4.11: composer card and footer, send and stop buttons, the agent menu as an overlay, the tab strip and header of the right panel, the terminal colours |
| Agent effort | M |
| Gate | Package 1 |
| Risk | Medium. The send and stop buttons change state logic only in their look, but a wrong state shows the wrong button |
| Undo | Minutes |
| Proof | `build/shots/look-4-composer-empty.png`, `-typed.png`, `-running.png`, in dark and light. `build/shots/look-4-menu.png` with the agent menu open. `build/shots/look-4-panel.png` with the right panel and its tab strip. `build/shots/look-4-terminal.png` |

**Critical path.** The longest outside wait is the owner decision on the controls with no function, because it changes the bottom bar and the composer footer in packages 2 and 4. Ask for it when package 1 starts. The lucide download is the second gate, and it blocks only the icon sheet.

**Final human review.** Spend it on the approval card (package 3), because it changes where the user answers an agent, and on the send and stop buttons (package 4).

## 9. Values not found in the source

| Value | Why | What this file uses |
|---|---|---|
| Tailwind 4 defaults: spacing unit 4, text sizes 12, 14, 16, 18 and 20 with their line heights, `leading-relaxed` 1.625, `leading-snug` 1.375, tracking values, `rounded` 4, the shadow scale | Tailwind is not installed in the reference checkout (no `node_modules`) | the published Tailwind 4 defaults |
| the 36 monogram ink hex values of section 1.6, and indigo 300 and 600 | they are Tailwind palette colours. The checkout has only their names | the Tailwind 4 default palette, computed from its oklch values |
| lucide SVG path data | `lucide-react` is not installed in the reference checkout | a builder must get `lucide-static` 0.564.0 |
| the pixel scale of the T3 Code screenshot | not known | no size in this file comes from the screenshot |
| the provider marks (Claude, Codex) as shapes | they are in `C/Icons.tsx`. This file gives only their colours | read the path data from `C/Icons.tsx` when the badge is built |
| the left inset 90 for the macOS window buttons | it is a default in a CSS variable that the desktop shell can change (`C/AppSidebarLayout.tsx:74`) | 90. Suture has `TRAFFIC_LIGHTS_W` 92 now |

## 10. Shared parts

Package 1 is in the checkout. This section lists each name that packages 2, 3 and 4 must use. Read it before you write code. Each draw function gets `app: App` and `p: Palette`, as before.

### 10.1 Rules

- Read each color, size and font from `app/theme.blood`. Do not write a hex value or a size in a draw file.
- In the sidebar, read `p.side.*`. The fields of `p` with the same role have the values of the main column.
- A field of `Palette` is the flat color on the canvas. For a role on another ground (a card, a bubble, a menu), use `p.on(ground, tint)`. For "color X at N%", use `at(ground, ink, alpha)`.
- Give `icon` an opaque color. The strokes of an icon lie over each other where they meet, so an ink with alpha has darker points there.
- Read the room beside the sidebar from `app.side_w()`. Do not read `SIDEBAR_W`: it is only the default width.
- `ui` gives an input handler to the node that closed last, and it keeps only the first handler of a node. So `tip_after` and `menu_after` go directly after their box, and a box has one of the two.
- Under an open menu, a key of the window does not work. A key for a menu must be in the box that blocks the others (see `overlay_at` in `app/overlay.blood`).
- The `ui` limits of section 6 stay. Letter spacing and equal-width digits do nothing on the Mac. The font functions set the two fields, so that the look is right on a host that has them.

### 10.2 Color tokens (`app/theme.blood`)

`palette(app.dark)` gives the `Palette`. The number is the token number of section 1.

| Tokens | Fields of `Palette` |
|---|---|
| 1 to 11 | `bg`, `chrome`, `card`, `popover`, `raised`, `fg`, `fg_soft`, `muted`, `placeholder`, `label`, `icon_muted` |
| 12 to 20 | `secondary`, `muted_fill`, `accent`, `on_accent`, `border`, `input`, `ring`, `primary`, `on_primary` |
| 21 to 29 | `message`, `on_message`, `send`, `send_hover`, `code_bg`, `code_block`, `code_inline`, `scroll_thumb`, `scroll_thumb_hover` |
| 30 to 42 | `side.bg`, `side.fg`, `side.muted`, `side.label`, `side.icon`, `side.icon_muted`, `side.row_hover`, `side.row_active`, `side.row_selected`, `side.border`, `side.control`, `side.accent`, `side.group_title` |
| light row ring | `side.row_ring`. It is clear in the dark appearance |
| 43 to 54 | `error`, `error_fg`, `error_surface`, `tool_error`, `warning`, `warning_fg`, `warning_surface`, `success`, `success_fg`, `info`, `info_fg`, `needs_input` |
| 55 to 63 | `diff_add`, `diff_del`, `diff_add_base`, `diff_del_base`, `stop`, `term_cursor`, `term_selection`, `search_match` with `on_search_match`, `search_active` with `on_search_active` |
| 64 to 73 | `composer`, `composer_outline`, `composer_highlight`, `menu`, `menu_border`, `tooltip`, `tooltip_border`, `kbd_border`, `kbd_fill`, `badge_fill` |
| 74 to 83 | `stage.top`, `stage.mid`, `stage.bottom`, `stage.highlight`, `stage.secondary`, `stage.tertiary`, `stage.line`, `stage.glow`, `stage.glow_mid`, `stage.sparkle` |
| 84 to 87 | `claude_mark`, `codex_mark`, `monogram[i]` (18 inks), `monogram_tile(ground, ink)` |

| Helper | Use |
|---|---|
| `p.on(ground: ui.Color, tint: Tint) -> ui.Color` | The flat form of a role with alpha on `ground`. `Tint` is `.Accent`, `.Border`, `.Input`, `.Secondary`, `.MenuBorder`, `.KbdBorder`, `.KbdFill` or `.CodeInline` |
| `at(ground, ink, alpha) -> ui.Color` | `ink` at `alpha` on `ground`, as one flat color |
| `p.dark: bool` | True for the dark appearance |
| `p.tokens() -> Vec<Token>` | Each token with its number and name, for the token sheet |
| `monogram_hue(name) -> u64`, `monogram_letters(name) -> str` | The color index and the letters of a project, by the rules of T3 Code |

The hover color of the stop button is `p.error`. The "Working" status is `p.info_fg`.

**Old names.** These fields of `Palette` keep the draw files of before the look packages in the build. Each package takes them out of its files. The last package deletes them from `Palette`.

| Old name | New name |
|---|---|
| `p.sidebar` | `p.side.bg` |
| `p.row_hover` | `p.side.row_hover` |
| `p.row_selected` | `p.side.row_active` |
| `p.outline` | `p.composer_outline` |
| `p.primary_hover` | `p.send_hover` |
| `p.destructive` | `p.stop` |
| `p.destructive_hover` | `p.error` |
| `p.running` | no token: the old teal. The new look uses `p.info_fg` |

Four names have a new meaning, and package 1 changed the draw files for them: `p.error`, `p.warning`, `p.success` and `p.info` are the base colors now (tokens 43, 47, 50 and 52). The text colors are `p.error_fg`, `p.warning_fg`, `p.success_fg` and `p.info_fg`. `p.label` is token 10 now: in the sidebar, read `p.side.label`. `p.accent` is white 4% now, and `p.code_bg` is token 25.

### 10.3 Radii, borders, shadows

| Name | Value |
|---|---|
| `RADIUS_SM`, `RADIUS_MD`, `RADIUS`, `RADIUS_LG`, `RADIUS_XL`, `RADIUS_2XL`, `RADIUS_3XL` | 4, 6, 8, 8, 12, 16, 20. A capsule is `corners: .Capsule` |
| `BORDER_W`, `RING_W`, `RING_SOFT`, `DISABLED_OPACITY` | 1, 2, 0.7, 0.64 |
| `SHADOW_XS`, `SHADOW_SM`, `SHADOW_MD`, `SHADOW_LG`, `SHADOW_TOOLTIP`, `SHADOW_CONTROL` | A `Shadow { blur, dy, alpha }` each |
| `shadow_composer(dark)`, `shadow_menu(dark)` | The shadow of the composer, and of a menu or a popover |
| `with_shadow(style: ui.Style, s: Shadow) -> ui.Style` | Puts a shadow in a style |
| `SCROLLBAR_W`, `SCROLLBAR_RADIUS`, `SCROLLBAR_END_GAP`, `SCROLLBAR_EDGE_GAP` | 6, 3, 4, 1 |
| `TOP_FADE`, `SIDEBAR_LIST_FADE`, `OVERLAY_FROST` | 24, 12, and the frost of a dark menu |

### 10.4 Text styles

Each function gives a `ui.Font`. The number is the style number of section 2.2.

`font_body` (1), `font_ui` (2), `font_ui_medium` (3), `font_brand` (4), `font_small` (5), `font_small_digits` (5 with equal-width digits), `font_small_medium` (6), `font_tooltip` (7), `font_tiny` (8), `font_micro` (9), `font_badge` (10), `font_badge_large` (11), `font_monogram` (12), `font_h1` (13), `font_h2` (14), `font_h3` (15), `font_h4` (16), `font_strong` (17), `font_code_inline` (18), `font_code_block` (19), `font_code_header` (20), `font_table` and `font_table_head` (21), `font_footnote` (22), `font_shortcut` (23), `font_diff_count` (24).

Old styles that stay until their files change: `font_code` (11 point mono of the tool cards), `font_mono_small`, `font_title` (the headline of the empty state, which T3 Code does not have).

### 10.5 Layout numbers

| Group | Names |
|---|---|
| base | `SPACE` 4, `TOPBAR_H` 52, `TOPBAR_PAD_X` 20 |
| sidebar | `SIDEBAR_W` 256 (default), `SIDEBAR_MIN_W` 208, `SIDEBAR_REST_MIN_W` 640, `SIDEBAR_CLOSE_SHARE` 0.25, `SIDEBAR_STRIP_W` 16, `SIDEBAR_STRIP_LINE` 2, `SIDEBAR_BORDER_W` 1, `SIDEBAR_INSET` 8, `SIDEBAR_ROW_INSET` 10, `SIDEBAR_CONTROL_GAP` 8, `STAGE_H` 80, `SEARCH_H` 32, `GROUP_HEADER_H` 32, `FOOT_BUTTON` 32, `MONOGRAM` 16 |
| thread card | `THREAD_CARD_H` 78, `THREAD_CARD_GAP` 2, `THREAD_CARD_PAD_X` 10, `THREAD_CARD_PAD_Y` 8, `THREAD_INDENT` 20 |
| title bar | `TITLEBAR_CONTROL` 28, `TITLEBAR_CONTROL_GAP` 12, `CONTROLS_RIGHT` 12, `toggle_left(app.window_buttons)` 10 or 90, `brand_left(app.window_buttons)` 50 or 130 |
| chat | `CHAT_MAX_W` 736, `CHAT_GUTTER` 48, `CHAT_GUTTER_NARROW` 12, `CHAT_TOP_PAD` 16 |
| right panel | `PANEL_W` 540, `PANEL_MIN_W` 360, `PANEL_MAX_SHARE` 0.7, `PANEL_REST_MIN_W` 640, `PANEL_SHEET_BELOW` 980, `PANEL_TABS_RIGHT` 112, `PANEL_TAB_H` 24, `PANEL_TAB_MAX_W` 144, `PANEL_HEADER_H` 36, `panel_max_w(win_w, row_w)` |
| icons | `ICON` 16, `ICON_SM` 14, `ICON_XS` 12, `ICON_STROKE` 1.75, `ICON_STROKE_TOOL` 2, `ICON_STROKE_CUT` 2.5 |
| overlays | `MENU_MIN_W` 160, `MENU_PAD` 4, `MENU_GAP` 4, `MENU_ITEM_H` 28, `MENU_ITEM_PAD_X` 8, `MENU_ITEM_GAP` 8, `POPOVER_W` 256, `POPOVER_W_WIDE` 320, `POPOVER_W_WIDEST` 384, `POPOVER_PAD` 16, `TOOLTIP_MAX_W` 320, `TOOLTIP_DELAY_MS` 600, `OVERLAY_MARGIN` 8 |
| terminal | `TERM_H` 280, `TERM_MIN_H` 180, `TERM_MAX_SHARE` 0.75 |

The old sizes of the sidebar rows (`SIDEBAR_ROW_H`, `SIDEBAR_ROW_GAP`, `SIDEBAR_GROUP_GAP`, `ROW_ACTION`, `TRAFFIC_LIGHTS_W`) stay until package 2 takes them out.

### 10.6 Buttons and toggles (`app/theme.blood` and `app/window.blood`)

| Name | Use |
|---|---|
| `ButtonSize` | `.Icon` 32, `.IconSm` 28, `.IconXs` 24, `.IconMicro` 20, `.Default`, `.Sm`, `.Xs`, `.Micro` |
| `ButtonKind` | `.Ghost`, `.GhostMuted`, `.Primary` (the variant `default` of T3 Code), `.Outline`, `.MediaNavigation` (on the star field) |
| `ButtonSpec { kind, size, ground, side, disabled, tip, keys, tip_below, icon, tint, hot_tint }` | What a button is. `ground` is the color under it, and it has no default. `side: true` in the sidebar. `tip` and `keys` are its tooltip |
| `icon_button(app, p, mut v, key, name, spec, move msg)` | A square button with one lucide icon |
| `text_button(app, p, mut v, key, name, label, spec, move msg)` | A button with a label, and an icon when `name` is not empty |
| `menu_button(app, p, mut v, key, name, spec, menu: Menu)` | An icon button that opens `menu` |
| `inert_button(app, p, mut v, key, name, spec)` | A control with no function: the normal look, no click, the tooltip "Not in Suture". Only for the bottom bar of the sidebar and the footer of the composer |
| `toggle_button(app, p, mut v, key, name, on: bool, spec, move msg)` | The toggle of section 3.1 |
| `button_metrics(size) -> ButtonMetrics`, `button_ink(p, kind, ground, side) -> ButtonInk`, `button_style(ink, metrics, disabled) -> ui.Style` | The numbers, the colors and the box style, for a button that you draw yourself |
| `toggle_style(p, ground, state)`, `toggle_icon(p, ground, state)`, `ToggleState { on, hot, disabled }`, `TOGGLE` 28 | The same for a toggle |
| `key_chip(p, mut v, key, text, ground, over: bool)` | A key chip such as "⇥ Tab" |
| `NOT_IN_SUTURE` | The tooltip text "Not in Suture" |

`ui` has no scale on hover or press and no inside shadow, so a button has no press scale and no control highlight.

### 10.7 Icons, marks and pictures (`app/window.blood`, `app/icons.blood`, `app/art.blood`)

| Name | Use |
|---|---|
| `icon(mut v, key, name, size, color)` | The one way to draw a lucide icon. `name` is a lucide file name, for example "square-pen". Stroke 1.75 |
| `icon_stroked(mut v, key, name, size, color, stroke)` | An icon with another stroke. A tool row uses `ICON_STROKE_TOOL` |
| `overlay_icon(mut v, key, name, size, color)` | `icon` for a box in a menu or a popover |
| `ICON_NAMES`, `ICON_COUNT` | The 84 names: the 65 of section 5.1, then `sun`, `moon`, `trash-2`, `folder`, `folder-open`, `folder-plus`, `chevron-up`, `arrow-up`, `arrow-down`, `clock`, `ban`, `circle-stop`, `circle-pause`, `shield-alert`, `sparkles`, `box`, `columns-2`, `rows-2`, `refresh-cw` |
| `filled_mark(mut v, key, mark: FilledMark, size, color, ground)` | A filled status mark. `FilledMark` is `.CircleCheck`, `.CircleAlert`, `.CircleHelp`, `.ShieldAlert`, `.User`, `.UserAlert` or `.AlarmClock`. `ground` is the color under the mark |
| `provider_mark(app, mut v, key, provider, size, opacity, fallback)` | The Claude or the Codex mark. An ACP agent shows the icon "bot" in `fallback` |
| `monogram(p, mut v, key, name, ground)` | The monogram tile of a project |
| `draw_stage(app, mut v, key)` | The star field: `app.side_w()` wide and `STAGE_H` high. Draw it first in a stack, under the header row |
| `draw_stage_button(app, mut v, key)` | The star field in the round send button |
| `spinner(mut v, key, size, color)` | The arc that turns, as before |

An unknown icon name draws an empty box. `icon` still takes the SF Symbol names that the old draw files have (`icon_alias`). Write lucide names in new code. To add an icon, add its file name to `EXTRA` in `app/icons_gen.py` and run the script: its first lines have the command. The provider marks and the star field are pictures that the loop makes after the first frame (`App.sync_art`), so the first frame has empty boxes for them, and a test with no window has none.

### 10.8 Tooltip, menu, popover and scroll bar (`app/overlay.blood`)

| Name | Use |
|---|---|
| `tip_after(app, mut v, id: u64, text, keys, below: bool)` | Gives the box that closed last a tooltip. The button helpers call it for `spec.tip` |
| `tip_key(mut v, key) -> u64` | One number for the control `key` in the open box, for `tip_after`. Take it before you draw the control |
| `menu_after(app, mut v, id, text, keys, below, menu: Menu)` | Makes the box that closed last the button of `menu`, with a tooltip |
| `menu_item(p, mut v, key, item: MenuItem, move msg)` | One item. `MenuItem { icon_name, label, keys, current, disabled, destructive }` |
| `menu_label(p, mut v, key, text)`, `menu_separator(p, mut v, key)` | A group label and a line |
| `menu_place(menu) -> MenuPlace` | Where a menu opens: `.Agent` above its button with the right edges in line, `.Panel` under with the right edges in line, each other one under with the left edges in line. To change a place or a width, ask the orchestrator |
| `menu_surface_style(p, pad) -> ui.Style` | The surface of a menu or a popover, if you draw one yourself |
| `scroll_thumb(p, mut v, key, view_h, content_h, at, inset)` | The 6 point thumb. Draw it in a stack over the list, as the last child. `thumb_place` gives its place |
| `draw_overlays(app, p, mut v)` | The layer of the tooltip and the menu. Only `draw` in `window.blood` calls it |

**The body of a menu.** `draw_overlays` draws the surface and calls one function for its content. Each function is in the draw file of its package, and package 1 made a first form of each:

| Menu | Function | File |
|---|---|---|
| `Menu.Agent` | `draw_agent_menu(app, p, mut v)` | `app/composer_view.blood` (package 4) |
| `Menu.Filter`, `Menu.Group { cwd }`, `Menu.Thread { id }` | `draw_side_menu(app, p, mut v)`. Read `app.menu` to know which one | `app/sidebar.blood` (package 2) |
| `Menu.Panel` | `draw_panel_menu(app, p, mut v)` | `app/changes.blood` (package 4) |
| `Menu.Named { name }` | `draw_named_menu(app, p, mut v)` | `app/chat.blood` (package 3) |

A box in a menu needs `overlay: true` in its style. The message of an item closes the menu: `on` does that for each message of a click or a key.

### 10.9 Messages (`Msg` in `app/state.blood`)

| Case | What it does |
|---|---|
| `ToggleSidebar` | Opens or closes the sidebar. Cmd+B sends it |
| `SidebarDrag { step: SideDrag }` | The drag of the resize strip: `.Start`, `.Move { dx }`, `.End`. Under a quarter of the minimum width, the sidebar closes |
| `SidebarEdge { over }` | The pointer is over the resize strip, for the 2 point line |
| `Search { text }`, `SearchClear` | The text of the search field |
| `Back`, `Forward` | The history buttons. Cmd+[ and Cmd+] send them |
| `ToggleTurn { key: TurnKey }` | Opens or folds the work of an ended turn. `TurnKey { thread, msg }` names the reply |
| `ToggleSection { section }` | Opens or closes `.Working` or `.Settled` |
| `TipHover`, `TipLeave`, `TipDue` | The tooltip. `tip_after` sends them |
| `OpenMenu { menu, anchor }`, `CloseMenu` | The menu. `menu_after` sends the first one |
| `PanelTab { tab }` | Shows `.Changes` or `.Terminal` in the right panel, and opens the panel |
| `TogglePanelMax` | Lets the right panel cover the chat column |
| `DismissError { thread }` | Takes the banner of the failed turn away |
| `CopyMessage { thread, msg }` | As before. It now also shows the check mark for `COPIED_MS` |
| `Resized { w, h, scale }` | As before, with the display scale |
| `ClockTick`, `MsgCopyDone { n }` | Timers. A draw file does not send them |

The old cases stay as they are: `NewThread`, `NewThreadIn`, `Select`, `DeleteThread`, `ToggleGroup`, `ToggleCard`, `PickFolder`, `ToggleTheme`, `ToggleTerminal`, `ToggleChanges`, `Approve`, `Deny`, `Send`, `Stop`, `PickProvider` and the others. `TogglePicker` and `App.picker_open` are the old agent picker: package 4 uses `Menu.Agent` in their place.

### 10.10 State (`App` in `app/state.blood`)

| Field or function | Use |
|---|---|
| `app.side_w() -> f32` | The width that the sidebar takes: 0 when it is closed. In a window under 896 points it is smaller than the width that the user set |
| `app.sidebar_closed`, `app.sidebar_w`, `app.sidebar_dragging`, `app.sidebar_edge` | The sidebar state. The settings keep the width and the closed flag |
| `app.layout_w() -> f32` | The window width for `changes_w` and `changes_cover`, which count with a sidebar of 256 |
| `app.search`, `app.search_hit(thread) -> bool` | The search text, and true for a thread that it selects |
| `app.can_back()`, `app.can_forward()` | For the disabled state of the history buttons |
| `app.turn_folded(i, m) -> bool` | True when the work of the reply `m` of the thread at `i` is folded. A turn that runs is never folded |
| `app.section_open(section) -> bool`, `app.working() -> Vec<u64>` | The sections, and the indexes of the threads with a turn |
| `app.menu_is(menu) -> bool`, `app.menu_anchor() -> Anchor` | The open menu |
| `app.tip_shown() -> Option<Tip>` | The tooltip that shows now |
| `app.panel_tab`, `app.panel_max` | The right panel. The panel is open when `app.changes.open` is true |
| `app.error_shown(i) -> bool` | True when the thread at `i` failed and its banner was not taken away |
| `app.msg_is_copied(thread, m) -> bool` | True while the copy button of a message shows the check mark |
| `app.now_ms`, `app.zone_s` | The time now and the time zone. The loop sets them. A demo run has the fixed time `DEMO_NOW_MS` |
| `app.any_busy() -> bool` | True when a turn runs. The loop then draws the window each second |
| `app.scale`, `app.art` | The display scale and the pictures. A draw file reads the pictures through `draw_stage` and `provider_mark` |
| `ago_text(now, then)`, `duration_text(ms)`, `clock_text(at, app.zone_s)`, `count_text(n)` | "10m", "1h 6m 35s", "12:55 pm", "1.4k". Each time is in milliseconds. A time that is not known gives an empty text |

### 10.11 Model data (`pkg/model`)

| Field or function | Use |
|---|---|
| `Message.at`, `Message.end` | When the message was made, and for a reply, when its last event came. Milliseconds since 1970. Zero when the time is not known |
| `Thread.updated_at` | The time of the last event: for the time on a thread row |
| `Thread.turn_started_at` | When the turn that runs now started: for "Working for 12s" and the status row |
| `thread.worked_ms(m) -> Option<i64>` | The length of the turn of the reply `m`: for "Worked for 17s" |
| `Thread.added`, `Thread.removed`, `Thread.diff_known` | The diff counts. They are known after the Changes panel read a diff of the thread |

`App.feed` in `app/rules.blood` gives each new message its time, so `pkg/turns` has no clock. Thread files have version 5, and settings files have version 4. Each older version loads.

### 10.12 Proof sheets and play steps

`build/suture --demo --sheet icons|tokens|stage|type --screenshot FILE` draws a sheet in place of the app (`app/sheets.blood`). Add `--light` for the light appearance. The icon sheet also shows the status marks, the provider marks, the monogram tiles, each button variant and a key chip. The stage sheet shows the header controls on the star field. The type sheet shows each text style, the short forms of times and counts, the shadows and the scroll bar thumb. Use a sheet to look at a shared part alone.

For a screenshot of a hover look, a tooltip or a menu in your own part, `--play` has three steps that name a node by its path from the root row, with `/` between two keys and `#N` for an index:

| Step | What it does |
|---|---|
| `click:id:NODE` | A click in the middle of the node, for example `click:id:side/head/toggle` |
| `hover:NODE` | Moves the pointer to the middle of the node. Add `wait:700` after it for the tooltip |
| `drag:id:NODE:DX:DY` | A drag from the middle of the node, for example the resize strip |

Each step prints the state of the shared parts (`play_look` in `app/play.blood`): the sidebar width, the search text and its hits, the place in the visited threads, the folded turns, the open menu, the tooltip, the panel tab, the error banner and the copied message.
