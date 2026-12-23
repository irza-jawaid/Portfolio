"""Home, directory, planned projects, methodologies, about and contact pages."""
from . import art
from .components import band, e, exhibit, football_field, project_card, status, table

AREAS = [("Business model analysis", "How a company earns revenue, what drives its costs and what capital it needs.", ""),
         ("Financial statements and forecasting", "Historical performance, working capital, capital expenditure and free cash flow.", ""),
         ("Discounted cash flow", "Forecast cash flows, cost of capital, terminal value and the bridge to equity.", "dcf"),
         ("Market-based valuation", "Trading comparables and precedent transactions, with the limits of each.", "comparables"),
         ("Sector-specific methods", "Dividend discount and residual income approaches for banks and utilities.", "ddm"),
         ("Testing the answer", "Sensitivities, scenarios and reconciliation across methods.", "sensitivity")]


def counts(projects):
    words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
    w = lambda n: words.get(n, str(n))
    parts = []
    for name, phrase in [("Completed", "completed"), ("In development", "in development"), ("Planned", "planned")]:
        n = sum(p["status"] == name for p in projects)
        if n:
            parts.append(f"{w(n)} {phrase}")
    return f"{w(len(projects)).capitalize()} companies", ", ".join(parts)


def home(site, projects):
    cat, rest = projects[0], projects[1:]
    total, mix = counts(projects)
    hero = f"""<div class="hero"><div class="wrap hero-in">
<div><h1>Company valuation, built from the business up.</h1>
<p class="lede">Independent, AI-assisted case studies in corporate finance and valuation, using public information. Directed and reviewed by an associate working in Deal Advisory, Corporate Finance.</p>
<p class="actions"><a class="btn btn-gold" href="projects/caterpillar.html">View the Caterpillar case study</a><a class="btn btn-line" href="research.html">All research</a></p></div>
<figure class="hero-exhibit"><figcaption>Caterpillar: valuation summary<span>{cat["status"]}</span></figcaption>
{football_field(["DCF: perpetuity growth", "DCF: exit multiple", "Trading comparables", "Precedent transactions"], dark=True)}
<p>Value ranges will appear once the model has been reviewed. No figures are shown until then.</p></figure></div></div>"""
    rows = "".join(
        f'<li><a href="projects/{p["slug"]}.html"><span class="cov-name">{e(p["name"])}</span><span class="cov-ind">{e(p["industry"])}</span>'
        f'<span class="cov-method">{p["methods"][0]}</span>{status(p["status"])}</a></li>' for p in rest)
    areas = "".join(
        f'<div class="area"><h3>{f"<a href=methodologies.html#{a}>{t}</a>" if a else t}</h3><p>{d}</p></div>' for t, d, a in AREAS)
    return hero + f"""
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Valuation case studies</h2><p>{total} with different economics, so that no two analyses can be run from the same template. Current position: {mix}.</p></div>
<div class="feature"><div class="feature-art">{art.plate("caterpillar", "crawler track")}</div>
<div class="feature-body">{status(cat["status"])}<h3><a href="projects/caterpillar.html">Caterpillar</a></h3><p>{cat["summary"]}</p>
<dl><div><dt>Industry</dt><dd>{cat["industry"]}</dd></div><div><dt>Methods planned</dt><dd>Discounted cash flow, trading comparables, precedent transactions</dd></div></dl></div></div>
<ul class="coverage">{rows}</ul></div></section>
<section class="sec sec-white"><div class="wrap">
<div class="sec-head"><h2>Areas of analytical focus</h2><p>The skills each case study is designed to demonstrate and develop.</p></div>
<div class="areas">{areas}</div></div></section>
<section class="sec"><div class="wrap split">
<div><h2>Professional background</h2></div>
<div><p class="big">{site["role"]} at {site["employer"]} since {site["since"]}. {site["degree"]} from {site["university"]}, majoring in {site["major"]}.</p>
<p>This portfolio is separate from that role. It is a way to study companies end to end and to show the reasoning behind each judgement.</p>
<p><a href="about.html">Read the profile</a></p></div></div></section>
<section class="cta"><div class="wrap split"><div><h2>Get in touch</h2></div>
<div><p>For opportunities in corporate finance, valuation, M&amp;A and investment analysis in Saudi Arabia and the wider GCC.</p><p><a class="btn btn-gold" href="contact.html">Contact details</a></p></div></div></section>"""


def research(site, projects):
    cards = "".join(project_card(p, art.plate(p["slug"], p["name"] + " theme")) for p in projects)
    filters = ('<div class="filters" role="group" aria-label="Filter by status" hidden>'
               + "".join(f'<button type="button" data-filter="{v}" aria-pressed="{str(v == "all").lower()}">{t}</button>'
                         for v, t in [("all", "All")] + [(s, s) for s in ["Completed", "In development", "Planned"] if any(p["status"] == s for p in projects)])
               + "</div>")
    rows = [(p["name"], [p["industry"], ", ".join(p["methods"]), p["status"]]) for p in projects]
    return band("Research and valuations", "Independent company case studies. Each takes its method from the economics of the business.") + f"""
<section class="sec"><div class="wrap">{filters}<div class="cards">{cards}</div></div></section>
<section class="sec sec-white"><div class="wrap"><h2>Coverage and planned methods</h2>
{table(["Company", "Industry", "Methods planned", "Status"], rows, caption="Coverage list")}</div></section>"""


def planned(site, p):
    steps = [("Business model and revenue drivers", "How the company makes money and what moves it"),
             ("Historical financial performance", "Trends from filings, adjusted where needed"),
             ("Forecasts and assumptions", "Driver-based projections with stated sources"),
             ("Valuation", ", ".join(p["methods"])),
             ("Sensitivities and findings", "What the value depends on and where it is uncertain")]
    note = ""
    if p.get("note"):
        note = f'<aside class="notice"><p>{p["note"]}</p><p>Source: <a href="{p["note_source"][1]}">{p["note_source"][0]}</a></p></aside>'
    qs = "".join(f"<li>{q}</li>" for q in p["questions"])
    head = f"""<div class="band project-band"><div class="wrap project-head"><div><p class="crumb"><a href="../research.html">Research and valuations</a></p>
<h1>{e(p["legal"])}</h1><p class="lede">{p["summary"]}</p><p class="head-meta">{status(p["status"])}<span>{p["industry"]}</span><span>{p["ticker"]}</span></p></div>
<div class="head-art">{art.plate(p["slug"], p["name"] + " theme")}</div></div></div>"""
    return head + f"""<section class="sec"><div class="wrap split"><div><h2>{p["status"]} case study</h2><p>{"Work has not started." if p["status"] == "Planned" else "Work is under way."} This page sets out the intended scope; it contains no published analysis or conclusions.</p></div>
<div>{note}<h3>Questions the analysis will address</h3><ul class="ruled">{qs}</ul>
{exhibit(1, "Proposed scope", table(["Stage", "Content"], [(a, [b]) for a, b in steps], caption="Proposed scope"), note="Methods are provisional until the research is done.")}
<p><a href="../projects/caterpillar.html">See the Caterpillar case study in development</a></p></div></div></section>"""


def methodologies(site):
    f = lambda x: f'<p class="formula">{x}</p>'
    items = [
        ("dcf", "Discounted cash flow", "<p>A DCF values a business as the present value of the cash it is expected to generate for all capital providers. Unlevered free cash flow is forecast over an explicit period, then discounted with a terminal value for the years beyond it.</p>"
         + f("FCFF = EBIT × (1 − tax rate) + D&amp;A − capital expenditure − increase in net working capital") + "<p>Its strength is that every assumption is visible. Its weakness is that small changes to long-term inputs can move the answer a great deal. For a cyclical business such as Caterpillar, the terminal year should reflect mid-cycle earnings, not a peak.</p>"),
        ("comparables", "Trading comparable companies", "<p>Listed peers show what the market currently pays for a unit of earnings, cash flow or book value. Selection rests on business model, growth, margins, risk and capital intensity, not industry labels alone.</p>"
         + f("Implied enterprise value = selected EV / EBITDA multiple × company EBITDA") + "<p>Multiples need a common calendar period and consistent treatment of one-off items, leases and finance subsidiaries. A median is a starting point; a premium or discount needs a reason.</p>"),
        ("precedents", "Precedent transactions", "<p>Prices paid in past acquisitions indicate what buyers have been willing to pay for control. The multiples usually include a control premium and expected synergies, and they reflect market conditions at the announcement date.</p><p>Relevance matters more than the number of deals. Older, much smaller or distressed transactions should be flagged or excluded.</p>"),
        ("wacc", "Weighted average cost of capital", "<p>WACC is the blended return required by equity and debt providers, used to discount unlevered cash flows.</p>"
         + f("WACC = E / (D + E) × cost of equity + D / (D + E) × cost of debt × (1 − tax rate)") + "<p>Weights should reflect market values and a sustainable target capital structure. The currency and inflation basis must match the cash flows.</p>"),
        ("cost-of-equity", "Cost of equity", "<p>Commonly estimated with the capital asset pricing model.</p>" + f("Cost of equity = risk-free rate + levered beta × equity risk premium")
         + "<p>Beta is often taken from peers, unlevered to remove the effect of their debt, then relevered at the target structure.</p>" + f("Levered beta = unlevered beta × [1 + (1 − tax rate) × D / E]")),
        ("cost-of-debt", "Cost of debt", "<p>The rate the company would pay to borrow today over a suitable term, not the average coupon on old debt. Traded bond yields, credit ratings and comparable issuers are the usual evidence.</p>" + f("After-tax cost of debt = pre-tax cost of debt × (1 − tax rate)")),
        ("terminal", "Terminal value", "<p>Captures value beyond the forecast period, and often forms most of enterprise value. Two methods are used to check each other.</p>"
         + f("Perpetuity growth: TV = final-year FCF × (1 + g) / (WACC − g)") + f("Exit multiple: TV = terminal-year EBITDA × selected multiple") + "<p>Long-run growth should be consistent with the economy the company operates in. The growth rate implied by an exit multiple should be calculated and questioned.</p>"),
        ("bridge", "Enterprise value and equity value", "<p>Enterprise value measures the operating business for all capital providers. Equity value is what belongs to shareholders.</p>" + f("Equity value = enterprise value − debt − preferred equity − non-controlling interests + cash and non-operating assets")),
        ("ddm", "Dividend discount and residual income", "<p>For banks, debt is closer to an operating input than to financing, so enterprise value methods are a poor fit. Equity is valued directly, from dividends the bank can pay within its capital requirements, or from returns above the cost of equity.</p>"
         + f("Gordon growth: value = next year's dividend / (cost of equity − g)") + f("Residual income: value = current book value + present value of (ROE − cost of equity) × opening book value")),
        ("sensitivity", "Sensitivity and scenario analysis", "<p>A sensitivity table changes one or two inputs to show how value responds. A scenario changes a consistent set of inputs together, for example lower volumes, weaker pricing and lower margins in a downturn. Both show how much confidence a single figure deserves.</p>"),
        ("reconciliation", "Reconciliation", "<p>Methods rarely agree. Reconciliation explains the differences and weights each by the quality of its evidence. Averaging without a reason hides the judgement that matters.</p>")]
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in items)
    body = "".join(f'<section class="rsec" id="{i}"><h2>{t}</h2>{b}</section>' for i, t, b in items)
    return band("Methodologies", "The principles applied across the case studies, and where each method can mislead.") + f"""
<div class="wrap report"><nav class="toc" aria-label="Contents"><details open><summary>Contents</summary><ul>{toc}</ul></details></nav><div class="report-body">{body}</div></div>"""


def about(site):
    name = e(site["name"]) if site["name"] else "About"
    timeline = table(["Item", "Detail"], [("Current role", [site["role"]]), ("Employer", [site["employer"]]), ("Since", [site["since"]]),
                                      ("Degree", [site["degree"]]), ("Major", [site["major"]]), ("University", [site["university"]])], caption="Profile")
    return band(name, "An early-career corporate finance professional building technical depth in valuation and financial analysis.") + f"""
<section class="sec"><div class="wrap split"><div><h2>Profile</h2></div><div>
<p class="big">I work as an Associate in Deal Advisory, Corporate Finance, at {site["employer"]}, where I am developing practical experience in financial analysis, valuation and transaction-related work.</p>
<p>My interest is in how a company's operations become a view of its value: the revenue drivers, the capital it needs, its cost of capital and the judgements in between. I am working towards an international career in corporate finance, valuation, M&amp;A and investment analysis, with a focus on Saudi Arabia and the wider GCC.</p>
{timeline}</div></div></section>
<section class="sec sec-white"><div class="wrap split"><div><h2>How the research is produced</h2></div><div>
<p>The case studies are developed independently with the help of AI tools, including Claude, which assist with research, modelling, analysis and drafting. I set the direction, supply context and assumptions, and review the work.</p>
<p>They use public information only. No employer or client information, templates or models are used, and none of this work was commissioned.</p></div></div></section>"""


def contact(site):
    def row(label, value, href=""):
        if not value:
            shown = '<span class="na">To be added</span>'
        elif href:
            shown = f'<a href="{e(href)}">{e(value)}</a>'
        else:
            shown = f"<span>{e(value)}</span>"
        return f"<li><span>{label}</span>{shown}</li>"
    linkedin = site["linkedin"].replace("https://", "").replace("www.", "")
    rows = (row("Email", site["email"], "mailto:" + site["email"])
            + row("LinkedIn", linkedin, site["linkedin"])
            + row("Curriculum vitae", "Download CV" if site["cv_file"] else "", "documents/" + site["cv_file"])
            + row("Location", site["location"]))
    return band("Contact", "For conversations about corporate finance, valuation, M&amp;A and investment analysis roles.") + f"""
<section class="sec"><div class="wrap split"><div><h2>Details</h2></div><div><ul class="docs">{rows}</ul></div></div></section>"""
