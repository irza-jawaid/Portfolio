"""Reusable building blocks shared by every page."""
import html

e = html.escape
NAV = [("Home", "index.html"), ("Research and valuations", "research.html"),
       ("Methodologies", "methodologies.html"), ("About", "about.html"), ("Contact", "contact.html")]

DISCLAIMER = ("All valuation analyses and research on this website are independently developed, AI-assisted case studies "
              "for illustrative and educational purposes, using publicly available information. They are not commissioned "
              "engagements, official valuations or investment recommendations, and they are not produced for, or endorsed by, "
              "any employer or client. Each analysis is subject to the assumptions, limitations and information available "
              "when it was prepared.")


def page(site, *, path, title, description, body, current=""):
    root = "../" * path.count("/")
    links = "".join(
        f'<li><a href="{root}{href}"{" aria-current=" + chr(34) + "page" + chr(34) if href == current else ""}>{label}</a></li>'
        for label, href in NAV)
    brand = site["name"] or site["brand"]
    sub = site["brand"] if site["name"] else site["brand_sub"]
    canonical = ""
    if site["base_url"]:
        canonical = f'<link rel="canonical" href="{e(site["base_url"].rstrip("/"))}/{path}">\n'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#101B2B">
{canonical}<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/css/main.css">
<script src="{root}assets/js/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="masthead">
  <div class="wrap masthead-in">
    <a class="brand" href="{root}index.html"><span class="brand-name">{e(brand)}</span><span class="brand-sub">{e(sub)}</span></a>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav" hidden>Menu</button>
    <nav id="nav" aria-label="Main"><ul>{links}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="footer">
  <div class="wrap footer-in">
    <div><p class="footer-brand">{e(brand)}</p><ul class="footer-nav">{links}</ul></div>
    <div><p class="disclaimer">{DISCLAIMER}</p><p class="updated">Last updated {e(site["updated"])}</p></div>
  </div>
</footer>
</body>
</html>
"""


def status(text):
    cls = {"In development": "dev", "Planned": "plan", "Completed": "done"}[text]
    return f'<span class="status status-{cls}">{text}</span>'


def exhibit(number, title, inner, source="", note=""):
    foot = ""
    if note:
        foot += f"<p>{note}</p>"
    if source:
        foot += f"<p>Source: {source}</p>"
    return (f'<figure class="exhibit"><figcaption><span class="ex-no">Exhibit {number}</span> {e(title)}</figcaption>'
            f'{inner}{"<div class=ex-foot>" + foot + "</div>" if foot else ""}</figure>')


def table(columns, rows, *, unit="", caption="Table", strong=()):
    """rows: [(label, [values])]. A value of None renders as a pending cell."""
    head = "".join(f'<th scope="col">{c}</th>' for c in columns[1:])
    body = ""
    for label, values in rows:
        cells = ""
        for i in range(len(columns) - 1):
            v = values[i] if values and i < len(values) else None
            cells += '<td class="pending"><span aria-label="Pending">–</span></td>' if v is None else f"<td>{v}</td>"
        body += f'<tr{" class=total" if label in strong else ""}><th scope="row">{label}</th>{cells}</tr>'
    u = f'<p class="unit">{unit}</p>' if unit else ""
    return (f'{u}<div class="table-scroll" tabindex="0" role="region" aria-label="{e(caption)}"><table>'
            f'<thead><tr><th scope="col">{columns[0]}</th>{head}</tr></thead><tbody>{body}</tbody></table></div>')


def football_field(methods, *, ranges=None, lo=None, hi=None, fmt="{:,.0f}", dark=False):
    """methods: labels. ranges: {label: (low, high)} from an approved model. Without ranges, shows a pending frame."""
    rows = ""
    if ranges:
        lo = lo if lo is not None else min(r[0] for r in ranges.values()) * .9
        hi = hi if hi is not None else max(r[1] for r in ranges.values()) * 1.1
    for m in methods:
        if ranges and m in ranges:
            a, b = ranges[m]
            left, width = (a-lo)/(hi-lo)*100, (b-a)/(hi-lo)*100
            bar = (f'<span class="ff-bar" style="left:{left:.2f}%;width:{width:.2f}%"></span>')
            val = f"{fmt.format(a)} to {fmt.format(b)}"
        else:
            bar, val = '<span class="ff-pending"></span>', "Pending"
        rows += f'<li><span class="ff-label">{m}</span><span class="ff-track">{bar}</span><span class="ff-val">{val}</span></li>'
    return f'<ul class="ff{" ff-dark" if dark else ""}">{rows}</ul>'


def bar_chart(periods, *, values=None, label="Chart", pending_text="Awaiting approved model output"):
    """Column chart. values (zero or positive) must come from an approved source; None shows an empty labelled frame."""
    if values and (len(values) != len(periods) or min(values) < 0):
        raise ValueError("bar_chart needs one non-negative value per period; show negative figures in a table")
    cols = ""
    for i, p in enumerate(periods):
        bar = ""
        if values:
            h = values[i] / (max(values) or 1) * 85
            bar = f'<b>{values[i]:,.1f}</b><i class="{"est" if p.endswith("E") else ""}" style="height:{h:.1f}%"></i>'
        short = p.replace("FY20", "FY")
        cols += f'<li><span class="col">{bar}</span><span class="per">{short}</span></li>'
    over = "" if values else f'<p class="chart-pending">{pending_text}</p>'
    return (f'<div class="chart{"" if values else " empty"}" role="img" aria-label="{e(label)}{"" if values else ", awaiting data"}">'
            f'<ul>{cols}</ul>{over}</div>')


def matrix(row_name, rows, col_name, cols, *, values=None):
    head = "".join(f'<th scope="col">{c}</th>' for c in cols)
    body = ""
    for i, r in enumerate(rows):
        tds = ""
        for j in range(len(cols)):
            base = " base" if i == len(rows)//2 and j == len(cols)//2 else ""
            v = values[i][j] if values else None
            tds += f'<td class="{"pending" if v is None else ""}{base}">{"–" if v is None else v}</td>'
        body += f'<tr><th scope="row">{r}</th>{tds}</tr>'
    return (f'<p class="unit">Rows: {row_name}. Columns: {col_name}. The outlined cell is the base case.</p>'
            f'<div class="table-scroll" tabindex="0" role="region" aria-label="{e(row_name)} against {e(col_name)}">'
            f'<table class="matrix"><thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table></div>')


def project_card(p, art, root=""):
    return (f'<article class="card" data-status="{p["status"]}">'
            f'<div class="card-art">{art}</div>'
            f'<div class="card-body"><h3><a href="{root}projects/{p["slug"]}.html">{e(p["name"])}</a></h3>'
            f'<p class="card-industry">{e(p["industry"])}</p><p>{e(p["summary"])}</p>'
            f'<div class="card-foot">{status(p["status"])}<span class="card-ticker">{p["ticker"]}</span></div></div></article>')


def band(title, intro="", extra="", cls=""):
    i = f'<p class="lede">{intro}</p>' if intro else ""
    return f'<div class="band {cls}"><div class="wrap"><h1>{title}</h1>{i}{extra}</div></div>'
