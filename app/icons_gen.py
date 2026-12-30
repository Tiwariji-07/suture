"""Writes app/icons.blood: the lucide icons of the Suture window and the provider marks.

The icons come from the npm package lucide-static at version 0.564.0 (ISC, see NOTICE.md).
The marks come from the T3 Code source (MIT, see NOTICE.md). Neither is in this checkout, so
get them first, in a folder outside the checkout:

    cd "$(mktemp -d)" && npm pack lucide-static@0.564.0 && tar -xzf lucide-static-0.564.0.tgz
    python3 -I /path/to/suture/app/icons_gen.py package/icons \
        /path/to/t3code/apps/web/src/components/logoPaths.ts /path/to/suture/app/icons.blood

To add an icon, add its lucide file name to EXTRA and run the script again. The test "the
commands of each icon draw the same shape as its SVG text" in app/look_tests.blood checks
the result.

usage: python3 -I icons_gen.py LUCIDE_ICONS_DIR T3_LOGO_PATHS_TS OUT_FILE
"""
import math, re, sys
import xml.etree.ElementTree as ET

ICONS_DIR, LOGO_TS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]

# docs/LOOK.md section 5.1, in its order, each name one time.
SPEC = """panel-left-close panel-left arrow-left arrow-right search x list-filter square-pen
chevron-down git-pull-request-arrow ellipsis folder-code circle-dashed circle-dot-dashed laptop bot
circle-dot pin git-branch alarm-clock circle shield user settings chart-no-axes-column gift
circle-arrow-up pencil square-menu panel-bottom panel-right maximize-2 minimize-2 chevron-right
copy check git-fork reply terminal hammer wrench eye globe brain list-todo message-circle code-xml
zap circle-alert triangle-alert wrap-text paperclip mic corner-up-right list-plus play plus
chevron-left messages-square file-diff files square-terminal earth arrow-up-right square""".split()
# Icons for functions that Suture has and T3 Code has in another place, and for the states
# of the Suture queue and tool cards.
EXTRA = """sun moon trash-2 folder folder-open folder-plus chevron-up arrow-up arrow-down clock ban
circle-stop circle-pause shield-alert sparkles box columns-2 rows-2 refresh-cw""".split()
NAMES = SPEC + EXTRA
assert len(set(NAMES)) == len(NAMES)

NUM = re.compile(r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")

def tokens(d):
    i, out = 0, []
    while i < len(d):
        ch = d[i]
        if ch.isalpha():
            out.append(ch); i += 1
        elif ch in " ,\t\r\n":
            i += 1
        else:
            m = NUM.match(d, i)
            if not m: raise ValueError("bad path at %d: %r" % (i, d[i:i + 12]))
            out.append(float(m.group(0))); i = m.end()
    return out

def flags_split(d):
    """Arc flags can be written with no separator ("a2 2 0 012 2"). Tokenize with care."""
    out, i, cmd, argi = [], 0, None, 0
    need = {"a": 7, "A": 7}
    while i < len(d):
        ch = d[i]
        if ch.isalpha():
            cmd = ch; argi = 0; out.append(ch); i += 1; continue
        if ch in " ,\t\r\n":
            i += 1; continue
        if cmd in need and argi % 7 in (3, 4):
            out.append(float(ch)); i += 1; argi += 1; continue
        m = NUM.match(d, i)
        if not m: raise ValueError("bad path at %d: %r" % (i, d[i:i + 12]))
        out.append(float(m.group(0))); i = m.end(); argi += 1
    return out

def arc_to_cubics(x1, y1, rx, ry, phi_deg, fa, fs, x2, y2):
    """W3C SVG 1.1 F.6.5 and F.6.6: endpoint arc to center form, then cubics of at most 90 degrees."""
    if rx == 0 or ry == 0 or (x1 == x2 and y1 == y2):
        return [("L", x2, y2)] if (x1, y1) != (x2, y2) else []
    rx, ry = abs(rx), abs(ry)
    phi = math.radians(phi_deg)
    cp, sp = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p, y1p = cp * dx + sp * dy, -sp * dx + cp * dy
    lam = x1p * x1p / (rx * rx) + y1p * y1p / (ry * ry)
    if lam > 1:
        s = math.sqrt(lam); rx *= s; ry *= s
    num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
    co = math.sqrt(max(0.0, num / den)) if den else 0.0
    if fa == fs: co = -co
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx, cy = cp * cxp - sp * cyp + (x1 + x2) / 2, sp * cxp + cp * cyp + (y1 + y2) / 2
    def ang(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
        return a
    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not fs and dt > 0: dt -= 2 * math.pi
    if fs and dt < 0: dt += 2 * math.pi
    n = max(1, int(math.ceil(abs(dt) / (math.pi / 2) - 1e-9)))
    step = dt / n
    k = 4.0 / 3.0 * math.tan(step / 4)
    out, a = [], t1
    def pt(a):
        ca, sa = math.cos(a), math.sin(a)
        return (cx + rx * ca * cp - ry * sa * sp, cy + rx * ca * sp + ry * sa * cp,
                -rx * sa * cp - ry * ca * sp, -rx * sa * sp + ry * ca * cp)
    px, py, pdx, pdy = pt(a)
    for j in range(n):
        b = a + step
        qx, qy, qdx, qdy = pt(b)
        if j == n - 1: qx, qy = x2, y2
        out.append(("C", px + k * pdx, py + k * pdy, qx - k * qdx, qy - k * qdy, qx, qy))
        a, px, py, pdx, pdy = b, qx, qy, qdx, qdy
    return out

def path_ops(d):
    t = flags_split(d)
    ops, i = [], 0
    x = y = sx = sy = 0.0
    lcx = lcy = None  # last cubic control, for S
    lqx = lqy = None  # last quad control, for T
    cmd = None
    def take(n):
        nonlocal i
        v = t[i:i + n]; i += n
        if len(v) != n or any(isinstance(a, str) for a in v): raise ValueError("short args in " + d)
        return v
    while i < len(t):
        if isinstance(t[i], str):
            cmd = t[i]; i += 1
            if cmd in "zZ":
                ops.append(("Z",)); x, y = sx, sy; lcx = lqx = None
                continue
        rel = cmd.islower()
        c = cmd.upper()
        if c == "M":
            a, b = take(2)
            if rel: a += x; b += y
            x, y = a, b; sx, sy = a, b
            ops.append(("M", x, y)); cmd = "l" if rel else "L"; lcx = lqx = None
        elif c == "L":
            a, b = take(2)
            if rel: a += x; b += y
            x, y = a, b; ops.append(("L", x, y)); lcx = lqx = None
        elif c == "H":
            (a,) = take(1)
            if rel: a += x
            x = a; ops.append(("L", x, y)); lcx = lqx = None
        elif c == "V":
            (b,) = take(1)
            if rel: b += y
            y = b; ops.append(("L", x, y)); lcx = lqx = None
        elif c == "C":
            v = take(6)
            if rel: v = [v[0] + x, v[1] + y, v[2] + x, v[3] + y, v[4] + x, v[5] + y]
            ops.append(("C",) + tuple(v)); lcx, lcy = v[2], v[3]; x, y = v[4], v[5]; lqx = None
        elif c == "S":
            v = take(4)
            if rel: v = [v[0] + x, v[1] + y, v[2] + x, v[3] + y]
            c1x, c1y = (2 * x - lcx, 2 * y - lcy) if lcx is not None else (x, y)
            ops.append(("C", c1x, c1y, v[0], v[1], v[2], v[3])); lcx, lcy = v[0], v[1]; x, y = v[2], v[3]; lqx = None
        elif c == "Q":
            v = take(4)
            if rel: v = [v[0] + x, v[1] + y, v[2] + x, v[3] + y]
            qx, qy = v[0], v[1]
            ops.append(("C", x + 2 / 3 * (qx - x), y + 2 / 3 * (qy - y), v[2] + 2 / 3 * (qx - v[2]), v[3] + 2 / 3 * (qy - v[3]), v[2], v[3]))
            lqx, lqy = qx, qy; x, y = v[2], v[3]; lcx = None
        elif c == "T":
            v = take(2)
            if rel: v = [v[0] + x, v[1] + y]
            qx, qy = (2 * x - lqx, 2 * y - lqy) if lqx is not None else (x, y)
            ops.append(("C", x + 2 / 3 * (qx - x), y + 2 / 3 * (qy - y), v[0] + 2 / 3 * (qx - v[0]), v[1] + 2 / 3 * (qy - v[1]), v[0], v[1]))
            lqx, lqy = qx, qy; x, y = v[0], v[1]; lcx = None
        elif c == "A":
            v = take(7)
            ex, ey = (v[5] + x, v[6] + y) if rel else (v[5], v[6])
            ops.extend(arc_to_cubics(x, y, v[0], v[1], v[2], int(v[3]), int(v[4]), ex, ey))
            x, y = ex, ey; lcx = lqx = None
        else:
            raise ValueError("unknown command %r in %s" % (cmd, d))
    return ops

K = 0.5522847498307936

def ellipse_ops(cx, cy, rx, ry):
    kx, ky = rx * K, ry * K
    return [("M", cx + rx, cy),
            ("C", cx + rx, cy + ky, cx + kx, cy + ry, cx, cy + ry),
            ("C", cx - kx, cy + ry, cx - rx, cy + ky, cx - rx, cy),
            ("C", cx - rx, cy - ky, cx - kx, cy - ry, cx, cy - ry),
            ("C", cx + kx, cy - ry, cx + rx, cy - ky, cx + rx, cy), ("Z",)]

def rect_ops(x, y, w, h, rx, ry):
    rx, ry = min(max(rx, 0), w / 2), min(max(ry, 0), h / 2)
    if rx <= 1e-9 or ry <= 1e-9:
        return [("M", x, y), ("L", x + w, y), ("L", x + w, y + h), ("L", x, y + h), ("Z",)]
    kx, ky = rx * K, ry * K
    return [("M", x + rx, y), ("L", x + w - rx, y),
            ("C", x + w - rx + kx, y, x + w, y + ry - ky, x + w, y + ry), ("L", x + w, y + h - ry),
            ("C", x + w, y + h - ry + ky, x + w - rx + kx, y + h, x + w - rx, y + h), ("L", x + rx, y + h),
            ("C", x + rx - kx, y + h, x, y + h - ry + ky, x, y + h - ry), ("L", x, y + ry),
            ("C", x, y + ry - ky, x + rx - kx, y, x + rx, y), ("Z",)]

def element_ops(el):
    tag = el.tag.split("}")[-1]
    g = lambda k, dflt=0.0: float(el.get(k, dflt))
    if tag == "path": return path_ops(el.get("d"))
    if tag == "circle": return ellipse_ops(g("cx"), g("cy"), g("r"), g("r"))
    if tag == "ellipse": return ellipse_ops(g("cx"), g("cy"), g("rx"), g("ry"))
    if tag == "line": return [("M", g("x1"), g("y1")), ("L", g("x2"), g("y2"))]
    if tag == "rect":
        rx = el.get("rx"); ry = el.get("ry")
        rx = float(rx) if rx is not None else (float(ry) if ry is not None else 0.0)
        ry = float(ry) if ry is not None else rx
        return rect_ops(g("x"), g("y"), g("width"), g("height"), rx, ry)
    if tag in ("polyline", "polygon"):
        nums = [float(m.group(0)) for m in NUM.finditer(el.get("points"))]
        ops = [("M", nums[0], nums[1])] + [("L", nums[k], nums[k + 1]) for k in range(2, len(nums), 2)]
        if tag == "polygon": ops.append(("Z",))
        return ops
    raise ValueError("element " + tag)

def body_of(name):
    text = open("%s/%s.svg" % (ICONS_DIR, name)).read()
    root = ET.fromstring(text)
    assert root.get("viewBox") == "0 0 24 24" and root.get("stroke-width") == "2", name
    assert root.get("fill") == "none" and root.get("stroke-linecap") == "round" and root.get("stroke-linejoin") == "round", name
    # The elements as they are in the file, one after the other, with no line breaks.
    inner = text[text.index(">", text.index("<svg")) + 1:text.rindex("</svg>")]
    lines = [ln.strip() for ln in inner.strip().split("\n") if ln.strip()]
    for el in root:
        for k in el.attrib:
            assert k in ("d", "cx", "cy", "r", "rx", "ry", "x", "y", "x1", "y1", "x2", "y2", "width", "height", "points"), (name, k)
    ops = []
    for el in root: ops.extend(element_ops(el))
    return "".join(lines), ops

def fnum(v):
    s = "%.4f" % v
    s = s.rstrip("0")
    if s.endswith("."): s += "0"
    if s in ("-0.0",): s = "0.0"
    return s

def flat(ops):
    out = []
    for op in ops:
        if op[0] == "M": out += [0.0, op[1], op[2]]
        elif op[0] == "L": out += [1.0, op[1], op[2]]
        elif op[0] == "C": out += [2.0] + list(op[1:])
        elif op[0] == "Z": out += [3.0]
    return out

logo = open(LOGO_TS).read()
def logo_path(const):
    m = re.search(const + r"\s*=\s*\n?\s*\"([^\"]+)\"", logo)
    assert m, const
    return m.group(1)
claude, openai = logo_path("CLAUDE_LOGO_PATH"), logo_path("OPENAI_LOGO_PATH")

# The shapes and glyphs of the filled status marks of T3 Code (`Icons.tsx:587-680`). A mark is
# a filled shape with a glyph cut out of it, and sometimes strokes beside it.
MARKS = [
    ("check", "m7.5 12 3 3 6-6"),
    ("alert", "M12 7v5.5M12 16.5h.01"),
    ("help", "M9.1 9a3 3 0 0 1 5.82 1c0 2-2.91 3-2.91 3M12 17h.01"),
    ("shield", "M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"),
    ("shield-alert", "M12 8v4M12 16h.01"),
    ("user-body", "M4 21a8 8 0 0 1 16 0z"),
    ("user-alert-body", "M2 21a8 8 0 0 1 12-6.9V21z"),
    ("user-alert", "M20 13v4.5M20 21h.01"),
    ("clock-hands", "M12 9.5V13l2.25 2"),
    ("clock-bells", "M5 3 2 6m20 0-3-3"),
]

bodies, spans, table = [], [], []
for n in NAMES:
    body, ops = body_of(n)
    assert '"' in body and "\\" not in body and "$" not in body
    f = flat(ops)
    spans.append((n, len(table), len(f)))
    table += f
    bodies.append((n, body))

mark_spans = []
for n, d in MARKS:
    f = flat(path_ops(d))
    mark_spans.append((n, d, len(table), len(f)))
    table += f

w = []
w.append("/// The icons of the window: the lucide icons that `docs/LOOK.md` section 5.1 names, and the")
w.append("/// Claude and Codex marks. This file is data: a script made it, and no person edits it by hand.")
w.append("///")
w.append("/// Source of the lucide icons: the package `lucide-static` at version 0.564.0, the files")
w.append("/// `icons/NAME.svg`. License: ISC, with parts from Feather under MIT. `NOTICE.md` has the text.")
w.append("/// Each file has a 24 unit box, no fill, stroke width 2, round caps and round joins.")
w.append("/// `icon_svg_body` gives the elements of a file as they are in it. `ICON_OPS` holds the same")
w.append("/// shapes as move, line and curve commands, for `paint_icon_ops`: each arc, circle and rectangle of")
w.append("/// a file is cubic curves there. `look_tests.blood` checks that the two forms draw the same.")
w.append("///")
w.append("/// Source of the provider marks: T3 Code, `apps/web/src/components/logoPaths.ts` at commit")
w.append("/// `edfaf010` (MIT, Copyright (c) 2026 T3 Tools Inc.). The marks are trademarks of their owners.")
w.append("namespace suture")
w.append("")
w.append("/// The number of lucide icons in this file.")
w.append("pub const ICON_COUNT: u64 = %d" % len(NAMES))
w.append("")
w.append("/// The lucide file names of the icons: first the %d icons of `docs/LOOK.md` section 5.1 in its" % len(SPEC))
w.append("/// order, then %d icons for functions and states that only Suture has." % len(EXTRA))
w.append("pub const ICON_NAMES: [str; %d] = [" % len(NAMES))
row = "   "
for n in NAMES:
    piece = ' "%s",' % n
    if len(row) + len(piece) > 100:
        w.append(row); row = "   "
    row += piece
w.append(row)
w.append("]")
w.append("")
w.append("/// The SVG elements of the icon `name`, as they are in its lucide file. Empty for a name that")
w.append("/// this file does not have. The window draws an icon from `ICON_OPS`. This text is the source")
w.append("/// of those commands, and the tests draw it to check them.")
w.append("priv fn icon_svg_body(name: str) -> str {")
for n, body in bodies:
    w.append('    if name == "%s" { return r#"%s"# }' % (n, body))
w.append('    ""')
w.append("}")
w.append("")
w.append("/// Where the commands of the icon `name` are in `ICON_OPS`: the first index and the count.")
w.append("/// The count is zero for a name that this file does not have.")
w.append("pub fn icon_span(name: str) -> (u64, u64) {")
for n, start, count in spans:
    w.append('    if name == "%s" { return (%d, %d) }' % (n, start, count))
w.append("    (0, 0)")
w.append("}")
w.append("")
w.append("/// Where the commands of a part of a filled status mark are in `ICON_OPS`. The parts come")
w.append("/// from T3 Code, `apps/web/src/components/Icons.tsx:587-680`: a filled shape, the glyph that is")
w.append("/// cut out of it, and the strokes beside it. Each is in the same 24 unit box.")
w.append("pub fn mark_span(part: str) -> (u64, u64) {")
for n, d, start, count in mark_spans:
    w.append('    // %s' % d)
    w.append('    if part == "%s" { return (%d, %d) }' % (n, start, count))
w.append("    (0, 0)")
w.append("}")
w.append("")
w.append("/// The commands of all icons, in the 24 unit box of lucide. A command is a kind and its")
w.append("/// numbers: `0 x y` moves, `1 x y` is a line, `2 c1x c1y c2x c2y x y` is a cubic curve, and `3`")
w.append("/// closes the shape.")
w.append("pub const ICON_OPS: [f32; %d] = [" % len(table))
row = "   "
for v in table:
    piece = " %s," % fnum(v)
    if len(row) + len(piece) > 110:
        w.append(row); row = "   "
    row += piece
w.append(row)
w.append("]")
w.append("")
w.append("/// The Claude mark: one filled shape in a box of 256 by 257 units.")
w.append("pub const CLAUDE_MARK_BOX: str = \"0 0 256 257\"")
w.append('pub const CLAUDE_MARK_PATH: str = "%s"' % claude)
w.append("")
w.append("/// The Codex mark: one shape with the even-odd fill rule, in a box of 411 units that starts at 100.")
w.append("pub const CODEX_MARK_BOX: str = \"100 100 411 411\"")
w.append('pub const CODEX_MARK_PATH: str = "%s"' % openai)
open(OUT, "w").write("\n".join(w) + "\n")
print("icons:", len(NAMES), "ops:", len(table), "claude:", len(claude), "openai:", len(openai))
