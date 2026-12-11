"""Draws the profile sections that only change when you edit this file.

Run:  python3 scripts/build_static.py
Edit the text and lists below, rerun, commit the changed files in assets/.
"""
from design import (THEMES, WIDTH, hline, icon_path, section_head, svg, text, vline, write)

# ---- content ---------------------------------------------------------------

STATEMENT = [
    "Backend + AI engineer. I build the services, queues",
    "and data paths that let language models do real",
    "work in production.",
]
FACTS = [
    ("Building", ["QuickLearn AI, a next-gen", "EdTech learning platform"]),
    ("Focus", ["APIs, agents, retrieval, evals"]),
    ("Open to", ["Open-source work on GenAI", "and backend infra"]),
]

# (row label, [(name, simple-icons slug or None, brand colour or monogram)])
STACK = [
    ("Languages", [("Python", "python", "#3776AB"), ("TypeScript", "typescript", "#3178C6"),
                   ("JavaScript", "javascript", "#E3C400"), ("C++", "cplusplus", "#00599C")]),
    ("Services", [("FastAPI", "fastapi", "#009688"), ("Node.js", "nodedotjs", "#5FA04E"),
                  ("Express", "express", "#1A1A1A")]),
    ("Data", [("PostgreSQL", "postgresql", "#4169E1"), ("MongoDB", "mongodb", "#47A248"),
              ("Redis", "redis", "#FF4438"), ("Kafka", "apachekafka", "#231F20")]),
    ("AI", [("LangChain", "langchain", "#1C3C3C"), ("LangGraph", "langgraph", "#1C3C3C"),
            ("MCP", "modelcontextprotocol", "#1A1A1A"), ("OpenAI", "openai", "#1A1A1A"),
            ("Claude", "claude", "#D97757"), ("Hugging Face", "huggingface", "#E5AA00"),
            ("Agno", None, "Ag")]),
    ("Infra", [("Docker", "docker", "#1D63ED"), ("AWS", "amazonwebservices", "#FF9900"),
               ("Linux", "linux", "#1A1A1A"), ("Actions", "githubactions", "#2088FF"),
               ("Git", "git", "#F03C2E")]),
]

# (file name, number, title, one line, stack)
WORK = [
    ("quicklearn", "01", "QuickLearn AI", "Next-gen EdTech learning platform.",
     "Node.js · MongoDB · LLMs"),
    ("ai-sales-agent", "02", "ai-sales-agent",
     "Sales intelligence that finds opportunities, explains why they match and what to do next.",
     "Python · FastAPI · LLMs"),
]

FLOW = [
    ("Client", "web · mobile"), ("API", "FastAPI · Express"), ("Queue", "Kafka · Redis"),
    ("Workers + LLM", "agents · tools · MCP"), ("Retrieval", "pgvector · Chroma"),
]
FLOW_NOTE = [
    "Plus the boring parts that keep it up: auth, rate limits, retries,",
    "idempotency keys, tracing, and a cost budget per request.",
]


# ---- sections --------------------------------------------------------------

def header(t):
    b = text(0, 16, "github.com/nandit27", 12, t["fg"], "mono", 500, spacing=1, upper=True)
    b += text(WIDTH, 16, "Profile / Rev. 2026", 12, t["muted"], "mono", anchor="end", spacing=1, upper=True)
    b += hline(28, t["fg"])
    b += text(-3, 120, "Nandit Kalaria", 76, t["fg"], "sans", 600, spacing=-2.6)
    for i, line in enumerate(STATEMENT):
        b += text(0, 172 + i * 35, line, 26, t["fg"])
    top = 172 + len(STATEMENT) * 35
    b += hline(top, t["rule"])
    col = (WIDTH - 48) / 3
    for i, (dt, dd) in enumerate(FACTS):
        x = round(i * (col + 24), 1)
        b += text(x, top + 30, dt, 12, t["muted"], "mono", spacing=1, upper=True)
        for j, line in enumerate(dd):
            b += text(x, top + 56 + j * 23, line, 16, t["fg"])
    return svg(top + 56 + 23 + 12, b, "Nandit Kalaria, Backend + AI engineer")


def keycap(x, y, slug, mark, t, uid):
    g = (f'<rect x="{x}" y="{y + 6}" width="64" height="64" rx="14" fill="#18181B" '
         f'opacity="{t["tile_shadow"]}" filter="url(#blur)"/>')
    g += f'<rect x="{x}" y="{y + 4}" width="64" height="64" rx="14" fill="{t["tile_edge"]}"/>'
    g += (f'<rect x="{x + 0.5}" y="{y + 0.5}" width="63" height="63" rx="13.5" fill="url(#face)" '
          f'stroke="#D3CDC3"/>')
    g += f'<rect x="{x + 10}" y="{y + 1.5}" width="44" height="1" rx="0.5" fill="#FFFFFF"/>'
    if slug:
        g += (f'<svg x="{x + 17}" y="{y + 17}" width="30" height="30" viewBox="0 0 24 24" '
              f'filter="url(#emboss)"><path fill="{mark}" d="{icon_path(slug)}"/></svg>')
    else:
        g += text(x + 32, y + 39, mark, 20, "#18181B", "mono", 500, anchor="middle", spacing=-0.4)
    return g


def stack(t):
    defs = ('<defs><filter id="blur" x="-30%" y="-30%" width="160%" height="160%">'
            '<feGaussianBlur stdDeviation="5"/></filter>'
            '<filter id="emboss" x="-20%" y="-20%" width="140%" height="150%">'
            '<feDropShadow dx="0" dy="1" stdDeviation="0.6" flood-color="#18181B" flood-opacity="0.22"/>'
            '</filter>'
            '<linearGradient id="face" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#FFFFFF"/><stop offset="0.55" stop-color="#F1EEE8"/>'
            '<stop offset="1" stop-color="#E6E2DA"/></linearGradient></defs>')
    b = defs + section_head("01", "Stack", t) + hline(44, t["fg"])
    y = 45
    row_h = 140
    for label, items in STACK:
        b += text(0, y + 22 + 37, label, 13, t["muted"], "mono", spacing=0.8, upper=True)
        for i, (name, slug, mark) in enumerate(items):
            cx = 204 + i * 96
            b += keycap(cx + 8, y + 22, slug, mark, t, f"{label}{i}")
            b += text(cx + 40, y + 22 + 68 + 22, name, 12, t["fg"], "mono", anchor="middle")
        y += row_h
        b += hline(y - 1, t["rule"])
    return svg(y, b, "Stack: " + ", ".join(n for _, items in STACK for n, _, _ in items))


def work_head(t):
    return svg(46, section_head("02", "Selected work", t) + hline(44, t["fg"]), "Selected work")


def work_row(item, t):
    _, num, name, desc, tech = item
    b = text(0, 40, num, 13, t["muted"], "mono")
    b += text(56, 40, name, 19, t["fg"], "sans", 600)
    b += text(56, 66, desc, 15, t["muted"])
    b += text(56, 90, tech, 12, t["muted"], "mono")
    b += (f'<path d="M{WIDTH - 18} 34 L{WIDTH - 6} 22 M{WIDTH - 16} 22 H{WIDTH - 6} V32" fill="none" '
          f'stroke="{t["fg"]}" stroke-width="1.5"/>')
    b += hline(111, t["rule"])
    return svg(112, b, f"{name}: {desc}")


def flow(t):
    b = section_head("03", "The part of the system I own", t)
    top, h = 44, 92
    w = WIDTH / len(FLOW)
    b += f'<rect x="0" y="{top}" width="{w:.1f}" height="{h}" fill="{t["shade"]}"/>'
    b += (f'<rect x="0.5" y="{top + 0.5}" width="{WIDTH - 1}" height="{h - 1}" fill="none" '
          f'stroke="{t["fg"]}"/>')
    for i, (name, tech) in enumerate(FLOW):
        x = i * w
        if i:
            b += vline(round(x, 1), top, top + h, t["fg"])
        b += text(round(x + 16, 1), top + 28, f"{i + 1:02d}", 11, t["muted"], "mono", spacing=1)
        b += text(round(x + 16, 1), top + 52, name, 16, t["fg"], "sans", 600)
        b += text(round(x + 16, 1), top + 74, tech, 12, t["muted"], "mono")
    y = top + h + 32
    for i, line in enumerate(FLOW_NOTE):
        b += text(0, y + i * 21, line, 13, t["muted"], "mono")
    return svg(y + 21 * len(FLOW_NOTE), b, "Client, API, queue, workers + LLM, retrieval")


if __name__ == "__main__":
    for theme, t in THEMES.items():
        write("header", theme, header(t))
        write("stack", theme, stack(t))
        write("work", theme, work_head(t))
        for item in WORK:
            write(f"work-{item[0]}", theme, work_row(item, t))
        write("flow", theme, flow(t))
    print("static sections written to assets/")
