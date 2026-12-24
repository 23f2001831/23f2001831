"""Draw everything that doesn't change daily: header, headings, cards and the two data panels.

Edit the text below, then run:  python3 scripts/panels.py
"""
import random

from draw import THEMES, save, text, text_width, wrap

# ---------- Content: edit here ----------

HEADINGS = {
    "activity": "My year on GitHub",
    "shipped": "Things you can open",
    "people": "One dot, one person",
    "tools": "What I used, and where",
    "now": "Right now",
}

# file name: (badge, kind, title, pitch, stack)
CARDS = {
    "vibe-studio": ("Live", "GenAI for content teams", "Vibe Studio",
        "An AI co-writer for content teams. One idea becomes a post for every platform, and people approve what goes live.",
        "React, FastAPI, Groq, Gemini"),
    "keep-your-spark": ("Live", "Open-source automation", "Keep Your Spark",
        "Stops free-tier apps from falling asleep. Pings most hosts, and opens Streamlit apps in a real browser.",
        "React, Supabase, Playwright, GitHub Actions"),
    "nilgiri-portal": ("Live", "Student community portal", "Nilgiri House Portal",
        "I built the first version and the backend: API, database and role-based access. Now run with a team.",
        "React, TypeScript, Vercel, Supabase"),
    "smart-mcq": ("Code", "NLP and deep learning", "Smart MCQ Solver",
        "Ranks the five options of a question. Compared TF-IDF, BiLSTM and DeBERTa, then shipped an ensemble.",
        "PyTorch, scikit-learn, Streamlit"),
}

PROJECTS = ["Nilgiri Portal", "Keep Your Spark", "Vibe Studio", "House Price API", "Cinema Forecast", "Smart MCQ"]

# tool: which projects use it (positions in PROJECTS). Checked against each repo's code.
TOOLS = {
    "TypeScript": [0, 1, 2], "React": [0, 1, 2], "PostgreSQL": [0, 1, 2], "Vercel": [0, 1, 2],
    "Supabase": [0, 1], "GitHub Actions": [1], "Playwright": [1], "LLM APIs": [2], "FastAPI": [2, 3],
    "Python": [1, 2, 3, 4, 5], "pandas": [3, 4, 5], "scikit-learn": [3, 4, 5],
    "XGBoost, LightGBM": [3, 4], "PyTorch": [5], "Transformers": [5],
}


# ---------- Drawing ----------

def paper_grid(w, h, t):
    """Light theme: graph-paper lines."""
    return (f'<defs><pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">'
            f'<path d="M28 0H0V28" fill="none" stroke="{t["accent2"]}" stroke-opacity=".08"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#grid)"/>')


def header(t):
    """Name, tagline and the theme's signature drawing."""
    dark = t["dark"]
    W, H = 1200, 400
    b = [f'<rect width="{W}" height="{H}" rx="18" fill="{t["bg"]}"/>']
    style = ""
    rnd = random.Random(4)

    if dark:
        # twinkling particle field
        style += "@keyframes tw{0%,100%{opacity:.08}50%{opacity:.9}}.p{animation:tw 4s ease-in-out infinite}"
        for i in range(110):
            x, y = rnd.uniform(10, W - 10), rnd.uniform(10, H - 10)
            c = rnd.choice([t["text"], t["text"], t["accent"], t["accent2"]])
            b.append(f'<rect class="p" x="{x:.0f}" y="{y:.0f}" width="2.6" height="2.6" fill="{c}" '
                     f'style="animation-delay:{rnd.uniform(0, 4):.2f}s"/>')
    else:
        b.append(paper_grid(W, H, t))

    # left: eyebrow, name, tagline, status
    x0 = 64
    if dark:
        b.append(text("Data Science, IIT Madras", "inter-bold", 20, x0, 98, t["accent2"]))
        b.append(text("Kirandwip", "syne", 88, x0, 190, t["text"], spacing=-0.03))
        b.append(text("Paul", "syne", 88, x0, 272, t["text"], spacing=-0.03))
        dot_x = x0 + text_width("Paul", "syne", 88, -0.03) + 6
        b.append(f'<rect x="{dot_x:.0f}" y="256" width="16" height="16" fill="{t["accent"]}"/>')
    else:
        b.append(text("Data Science, IIT Madras", "caveat", 30, x0, 98, t["accent"]))
        b.append(text("Kirandwip Paul", "serif", 96, x0, 212, t["text"], spacing=-0.01))

    tag_y = 318 if dark else 270
    parts = [("I turn ", t["muted"]), ("raw data", t["accent"]), (" into ", t["muted"]),
             ("models", t["accent"]), (" people actually use.", t["muted"])]
    cx = x0
    for txt, col in parts:
        b.append(text(txt, "inter", 23, cx, tag_y, col))
        cx += text_width(txt, "inter", 23)

    # status line with a pulsing dot
    style += "@keyframes pulse{0%,100%{r:5}50%{r:8}}.pulse{animation:pulse 2s ease-in-out infinite}"
    sy = tag_y + 46
    b.append(f'<circle cx="{x0 + 6}" cy="{sy - 6}" r="9" fill="{t["accent2"]}" fill-opacity=".18"/>'
             f'<circle class="pulse" cx="{x0 + 6}" cy="{sy - 6}" r="5" fill="{t["accent2"]}"/>')
    b.append(text("Open to Data Science / AI Engineer roles", "inter", 16, x0 + 22, sy, t["muted"]))

    # right: the theme's signature visual
    b.append(pipeline(t) if dark else scatter(t))
    return W, H, b, style


def pipeline(t):
    """Dark: the 5-stage pipeline with a glowing data point travelling along it."""
    path = "M800 80 C 1000 80, 1000 160, 900 180 S 760 260, 900 290 S 1080 320, 1100 330"
    stages = [(800, 80, "Collect"), (965, 125, "Clean"), (880, 196, "Features"),
              (930, 296, "Model"), (1100, 330, "Ship")]
    out = [f'<defs><filter id="glow"><feGaussianBlur stdDeviation="4" result="b"/>'
           f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
           f'<path id="pipe" d="{path}" fill="none" stroke="{t["line"]}" stroke-width="3"/>',
           f'<path d="{path}" fill="none" stroke="{t["accent"]}" stroke-width="3" stroke-dasharray="6 10" '
           f'stroke-opacity=".7"><animate attributeName="stroke-dashoffset" from="160" to="0" dur="3s" '
           f'repeatCount="indefinite"/></path>']
    # where each label sits relative to its node, so none overlaps the line
    side = {"Collect": "above", "Clean": "right", "Features": "below", "Model": "below", "Ship": "above"}
    for x, y, label in stages:
        out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="3"/>')
        w = text_width(label, "inter", 14)
        lx, ly = {"right": (x + 20, y + 5), "left": (x - w - 20, y + 5),
                  "below": (x - w / 2 + 14, y + 28), "above": (x - w / 2, y - 18)}[side[label]]
        out.append(text(label, "inter", 14, lx, ly, t["muted"]))
    out.append(f'<circle r="7" fill="{t["accent2"]}" filter="url(#glow)">'
               f'<animateMotion dur="5s" repeatCount="indefinite" rotate="auto">'
               f'<mpath href="#pipe"/></animateMotion></circle>')
    return "".join(out)


def scatter(t):
    """Light: points appear, then a least-squares line draws itself, with a handwritten note."""
    bx, by, bw, bh = 760, 70, 380, 260
    rnd = random.Random(7)
    pts = []
    for _ in range(40):
        x = rnd.uniform(0, 100)
        pts.append((x, 0.6 * x + 20 + rnd.uniform(-17, 17)))
    n = len(pts)
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    slope = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    icpt = my - slope * mx
    sx = lambda x: bx + x / 100 * bw
    sy = lambda y: by + bh - y / 100 * bh

    out = [f'<style>@keyframes pop{{0%{{opacity:0}}100%{{opacity:1}}}}'
           f'.pt{{opacity:0;animation:pop .3s ease forwards}}'
           f'@keyframes draw{{to{{stroke-dashoffset:0}}}}'
           f'.fit{{stroke-dasharray:520;stroke-dashoffset:520;animation:draw 1.4s 1.6s ease forwards}}'
           f'.note{{opacity:0;animation:pop .6s 3s forwards}}</style>',
           f'<path d="M{bx} {by}V{by + bh}H{bx + bw}" fill="none" stroke="{t["text"]}" stroke-width="1.6"/>']
    for i, (x, y) in enumerate(pts):
        out.append(f'<circle class="pt" style="animation-delay:{i * 0.035:.2f}s" cx="{sx(x):.1f}" '
                   f'cy="{sy(y):.1f}" r="4.5" fill="none" stroke="{t["accent2"]}" stroke-width="1.8"/>')
    out.append(f'<line class="fit" x1="{sx(0):.1f}" y1="{sy(icpt):.1f}" x2="{sx(100):.1f}" '
               f'y2="{sy(icpt + slope * 100):.1f}" stroke="{t["accent"]}" stroke-width="3.5" stroke-linecap="round"/>')
    note = f"ŷ = {slope:.2f}x + {icpt:.1f}"
    out.append(f'<g class="note">{text(note, "caveat", 30, bx + 10, by + 4, t["accent"])}'
               f'{text("fitted by least squares", "caveat", 22, bx + 10, by + 30, t["text"])}</g>')
    return "".join(out)


def heading(t, title):
    size = 30 if t["dark"] else 38
    width = round(text_width(title, t["display"], size, t["tight"])) + 4
    return width, 46, [text(title, t["display"], size, 0, 34, t["text"], t["tight"])], ""


def card(t, badge, kind, title, pitch, stack):
    W, H = 600, 260
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{16 if t["dark"] else 3}" '
         f'fill="{t["surface"]}" stroke="{t["line"]}" stroke-width="1.5"/>']
    if not t["dark"]:  # a strip of tape
        b.append(f'<rect x="250" y="-6" width="100" height="22" fill="{t["accent"]}" '
                 f'fill-opacity=".14" transform="rotate(-2 300 5)"/>')
    pill = text_width(badge, "inter-bold", 16) + 24
    b.append(f'<rect x="30" y="28" width="{pill:.0f}" height="30" rx="15" fill="{t["green"]}"/>')
    b.append(text(badge, "inter-bold", 16, 42, 49, "#06210f" if t["dark"] else "#ffffff"))
    b.append(text(kind, "inter", 17, 30 + pill + 12, 49, t["muted"]))
    b.append(text(title, t["display"], 32 if t["dark"] else 40, 30, 106, t["text"], t["tight"]))
    for i, line in enumerate(wrap(pitch, "inter", 19, W - 60)):
        b.append(text(line, "inter", 19, 30, 141 + i * 27, t["muted"]))
    b.append(text(stack, "inter-bold", 16, 30, 236, t["text"]))
    # A clear margin inside the image keeps neighbouring cards apart
    return W + 16, H + 16, ['<g transform="translate(8 8)">', *b, "</g>"], ""


def people(t):
    """Three groups at the same scale: 5,000, 3,000 and 50 dots."""
    step, rows, top = 4.4, 50, 6
    floor = top + rows * step
    b = [f'<defs>' + "".join(
        f'<pattern id="{name}" width="{step}" height="{step}" patternUnits="userSpaceOnUse" y="{top}" x="{x}">'
        f'<circle cx="2.2" cy="2.2" r="1.45" fill="{color}"/></pattern>'
        for name, color, x in (("a", t["accent2"], 0), ("b", t["line"], 476),
                               ("c", t["accent"], 476), ("d", t["green"], 776))) + '</defs>']
    block = lambda name, x, cols, n_rows: (
        f'<rect x="{x}" y="{floor - n_rows * step:.1f}" width="{cols * step:.1f}" '
        f'height="{n_rows * step:.1f}" fill="url(#{name})"/>')
    b += [block("a", 0, 100, 50),                             # 5,000 students
          block("c", 476, 9, 50), block("b", 476 + 9 * step, 51, 50),  # 450 of 3,000 = top 15%
          block("d", 776, 10, 5)]                             # 50 students
    captions = [(0, "5,000+ students", t["accent2"], ["The Nilgiri House portal is for them."]),
                (476, "Top 15% of 3,000+", t["accent"], ["Cinema Audience Forecasting,", "an ML competition."]),
                (776, "50+", t["green"], ["students", "mentored"])]
    for x, title, color, lines in captions:
        b.append(text(title, "inter-bold", 21, x, floor + 32, color))
        for i, line in enumerate(lines):
            b.append(text(line, "inter", 16, x, floor + 56 + i * 21, t["muted"]))
    return 880, 310, b, ""


def tools(t):
    """Tools down the side, projects across the top, a dot where they meet."""
    left, col, top, row = 190, 115, 62, 27
    b = []
    for i, project in enumerate(PROJECTS):
        x = left + (i + .5) * col
        for j, line in enumerate(wrap(project, "inter-bold", 15, col - 12)):
            b.append(text(line, "inter-bold", 15, x, 16 + j * 19, t["text"], anchor="middle"))
    for r, (tool, used) in enumerate(TOOLS.items()):
        y = top + (r + .5) * row
        b.append(text(tool, "inter", 16, 0, y + 5, t["text"]))
        xs = [left + (i + .5) * col for i in used]
        b.append(f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{t["accent"]}" stroke-width="2"/>')
        for i in range(len(PROJECTS)):
            on = i in used
            b.append(f'<circle cx="{left + (i + .5) * col}" cy="{y}" r="{7 if on else 1.6}" '
                     f'fill="{t["accent"] if on else t["line"]}"/>')
    return 880, top + row * len(TOOLS) + 4, b, ""


for theme, t in THEMES.items():
    save("header", theme, *header(t))
    save("people", theme, *people(t))
    save("tools", theme, *tools(t))
    for name, title in HEADINGS.items():
        save(f"heading-{name}", theme, *heading(t, title))
    for name, content in CARDS.items():
        save(name, theme, *card(t, *content))
