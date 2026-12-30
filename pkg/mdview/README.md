# suture.mdview

Draws Markdown into a `ui.View`. The caller keeps one `Document` for each message, adds each delta to it, and passes it to `view` in `draw`.

```blood
// Once, when the window is open: register the italic fonts and measure the fonts.
let theme = suture.mdview.Theme.dark()
theme.faces = suture.mdview.bind_fonts(mut sh, ui.FACE_USER)
let metrics = suture.mdview.Metrics.from_window(sh, theme)

// In `on`, for each delta of a reply.
doc.append(delta)                 // or doc.set_text(whole_text)
doc.layout(width, theme, metrics)
// When the reply ends.
doc.finish()
doc.layout(width, theme, metrics)

// In `draw`.
suture.mdview.view(mut v, "md", doc, theme, suture.mdview.Visible { top, bottom },
    { href => Msg.OpenLink { href: href.clone() } },
    { id => Msg.CopyCode { id } })

// In `on`, for the copy message.
let text = doc.code(id)
```

## How it works

- `block.blood` turns the block and inline events of the `md` package into blocks. A block is one top-level construct: a paragraph, a heading, a code block, a table, a rule, or a whole list or quote.
- `doc.blood` holds the text and the blocks. `append` parses only the end of the text. The blocks before the last block that starts on a complete line are final, and later text does not change them.
- `repair.blood` finds the construct that is open at the end of a stream (`**bo`, a link without `)`, a table without its delimiter row) and finishes it for display. `finish` parses the end one more time without repairs.
- `layout.blood` breaks lines with the advance tables of `metrics.blood` and stores text runs and shapes at fixed positions. A code block that grows continues after its last complete line.
- `view.blood` paints the runs and shapes of the blocks inside `Visible`. Each copy button is a node. A link click goes through `on_input` of its block.

## Limits

- The view does not select or copy drawn text. `pkg/ui` has selection only in text fields and editors.
- A link reference definition (`[name]: url`) applies only to the blocks parsed with it. A definition that arrives after its use does not change a final block.
- Images draw as their description text with the link color.
- Line breaking uses one advance for each character, without kerning. A run after a change of style can start up to 1 point off.
- A long list or quote is one block, so each delta parses and lays out the whole list again.
