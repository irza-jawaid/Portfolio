"""Caterpillar case study. Edit the text here. Put approved model figures into the exhibits below."""
from .components import bar_chart, exhibit, football_field, matrix, status, table

HIST = ["FY2021A", "FY2022A", "FY2023A", "FY2024A", "FY2025A"]
FCST = ["FY2026E", "FY2027E", "FY2028E", "FY2029E", "FY2030E"]
TENK = ('<a href="https://www.sec.gov/Archives/edgar/data/18230/0000018230-26-000008-index.html">'
        'Caterpillar Form 10-K for the year ended 31 December 2025</a>')

SECTIONS = [("overview", "Project overview"), ("background", "Company background"), ("model", "Business model"),
            ("segments", "Revenue segments"), ("operations", "Operating structure"), ("historical", "Historical performance"),
            ("forecasts", "Forecasts and assumptions"), ("dcf", "DCF valuation"), ("comparables", "Comparable companies"),
            ("precedents", "Precedent transactions"), ("reconciliation", "Valuation reconciliation"),
            ("sensitivity", "Sensitivity analysis"), ("findings", "Key findings"), ("documents", "Supporting documents")]


def pending(what):
    return f'<p class="pending-note"><strong>Pending.</strong> {what}</p>'


def sec(sid, body):
    title = dict(SECTIONS)[sid]
    n = [s for s, _ in SECTIONS].index(sid) + 1
    return f'<section class="rsec" id="{sid}"><h2><span class="sec-no">{n}</span>{title}</h2>{body}</section>'


def flow():
    return """<div class="flow">
 <div class="flow-row">
  <div class="node"><h4>Caterpillar</h4><p>Designs and manufactures machines, engines, turbines and parts</p></div>
  <div class="link"><span>Equipment and parts</span></div>
  <div class="node"><h4>Independent Cat dealers</h4><p>Hold territory rights; sell, rent and service equipment. Turbines and locomotives are sold directly</p></div>
  <div class="link"><span>Sales, rental, service</span></div>
  <div class="node"><h4>End customers</h4><p>Construction, mining, energy, power generation, rail and industrial users</p></div>
 </div>
 <div class="flow-under">
  <div class="node gold"><h4>Cat Financial</h4><p>Wholly owned finance arm: customer loans and leases, plus dealer wholesale financing</p></div>
  <div class="node gold"><h4>Aftermarket loop</h4><p>Each machine in the field creates later demand for parts, maintenance and remanufacturing</p></div>
 </div>
</div>"""


def build(p, art):
    n = iter(range(1, 60))
    ex = lambda title, inner, source="", note="": exhibit(next(n), title, inner, source, note)

    overview = table(["Item", "Detail"], [
        ("Company", ["Caterpillar Inc. (NYSE: CAT)"]), ("Industry", ["Industrial machinery and power equipment"]),
        ("Status", [p["status"]]), ("Valuation date", ["To be set with the model"]),
        ("Analysis period", ["Proposed: FY2021 to FY2025 actuals, FY2026 to FY2030 forecasts"]),
        ("Approaches planned", ["Discounted cash flow, trading comparables, precedent transactions"])], caption="Project details")
    s = sec("overview", "<p>This case study asks what Caterpillar is worth, starting from how the business earns money across a demand cycle. "
            "The written framework below is in place. Financial statements analysis and valuation outputs will be added once the model has been reviewed.</p>"
            + ex("Project details", overview))

    facts = table(["Reported measure", "Value"], [
        ("Founded", ["1925, as Caterpillar Tractor Co."]), ("Headquarters", ["Irving, Texas"]),
        ("Sales and revenues, FY2025", ["US$67.6 billion"]), ("Order backlog, end of FY2025", ["US$51.2 billion (FY2024: US$30.0 billion)"]),
        ("Dealer network", ["41 dealers in the United States and 109 outside it"])], caption="Reported company facts")
    peers = table(["Segment", "Competitors named by the company"], [
        ("Construction Industries", ["Komatsu, Volvo Construction Equipment, CNH (CASE), Hitachi, XCMG, Sany"]),
        ("Resource Industries", ["Komatsu, Liebherr, Sandvik, Epiroc; Wabtec and Alstom in rail"]),
        ("Power & Energy", ["Cummins, Rolls-Royce Power Systems, Siemens Energy, Deutz"]),
        ("Financial Products", ["Banks and manufacturers' finance arms"])], caption="Competitors by segment")
    s += sec("background", "<p>Caterpillar is a global manufacturer of construction and mining equipment, engines, industrial gas turbines and "
             "locomotives. It was reorganised as Caterpillar Inc. in 1986 and sells under the Cat brand and a set of other brands. "
             "Its markets are tied to construction activity, mining investment, energy infrastructure and, increasingly, demand for on-site and backup power.</p>"
             + ex("Company facts", facts, TENK)
             + ex("Competitive landscape", peers, TENK, "Rail competitors are shown under Resource Industries following the January 2026 segment change. This is not the valuation peer set."))

    s += sec("model", "<p>Caterpillar mostly does not sell to the final user. Independent dealers buy equipment, carry inventory and look after customers, "
             "so reported sales reflect both end-user demand and changes in dealer stock levels. Two further features shape the economics: "
             "a finance business that supports purchases, and an installed base that generates parts and service revenue after the first sale.</p>"
             + ex("How value moves through the business", flow(), TENK)
             + '<div class="two"><div><h3>Where revenue comes from</h3><ul class="ruled"><li>New machines, engines and turbines</li><li>Aftermarket parts</li>'
               '<li>Services, including remanufacturing and digital support</li><li>Interest, lease and insurance income from Financial Products</li></ul></div>'
               '<div><h3>What drives cost and capital</h3><ul class="ruled"><li>Steel, castings, forgings and purchased components</li><li>Labour and manufacturing overhead</li>'
               '<li>Research, development and selling costs</li><li>Plant capacity, inventory and the Cat Financial loan and lease book</li></ul></div></div>')

    segs = table(["Segment", "Main products", "Main end markets"], [
        ("Power & Energy", ["Reciprocating engines, generator sets, gas turbines, compressors", "Oil and gas, power generation, marine, industrial"]),
        ("Construction Industries", ["Excavators, wheel loaders, motor graders, backhoe loaders, compactors", "Infrastructure and building construction, rental, quarry and aggregates"]),
        ("Resource Industries", ["Large mining trucks, shovels, draglines, autonomy technology; rail from 2026", "Surface and underground mining, heavy construction, rail"]),
        ("Financial Products", ["Loans, leases, dealer financing, insurance", "Cat customers and dealers"])], caption="Segment overview")
    s += sec("segments", "<p>Caterpillar reports three equipment segments and Financial Products. The rail business moved from Power & Energy "
             "to Resource Industries with effect from 1 January 2026, so historical segment data must be restated on one basis before it is compared.</p>"
             + ex("Segments", segs, TENK)
             + ex("Sales by segment", bar_chart(HIST, label="Sales by segment, FY2021 to FY2025"), note="To be shown on the post-2026 segment basis."))

    drivers = table(["Business feature", "Why it matters", "Model line affected"], [
        ("Dealer inventory", ["Stocking and destocking can move sales away from end demand", "Volume and revenue"]),
        ("Price realisation", ["Pricing can offset or amplify volume and input costs", "Revenue and gross margin"]),
        ("Cycle exposure", ["Fixed costs magnify changes in volume", "Operating margin"]),
        ("Aftermarket and services", ["Usually steadier than new equipment sales", "Revenue mix and margin"]),
        ("Captive finance", ["Its debt funds lending, so it differs from manufacturing debt", "Enterprise value to equity bridge"]),
        ("Capacity expansion", ["Spending runs ahead of the revenue it supports", "Capital expenditure and depreciation"])], caption="Operating features and model lines")
    s += sec("operations", "<p>The company separates <em>Machinery, Power & Energy</em>, which designs and makes products, from <em>Financial Products</em>. "
             "The analysis keeps that separation, because a lending business and a manufacturer carry different risk, leverage and cash flow.</p>"
             + ex("From operating features to the model", drivers, note="Analytical framework for this case study, to be tested against the historical data."))

    pl = table(["US$ millions", *HIST], [(r, []) for r in ["Sales and revenues", "Revenue growth", "Operating profit", "Operating margin", "EBITDA", "EBITDA margin", "Profit attributable to shareholders"]], caption="Income statement summary")
    cf = table(["US$ millions", *HIST], [(r, []) for r in ["Operating cash flow", "Capital expenditure", "Free cash flow (MP&E)", "Net working capital", "Cash", "Debt: Machinery, Power & Energy", "Debt: Financial Products"]], caption="Cash flow and balance sheet summary")
    s += sec("historical", pending("Figures will be taken from audited filings through the approved model, with commentary on the trends that matter.")
             + ex("Income statement summary", pl) + ex("Cash flow and balance sheet summary", cf)
             + '<div class="two">' + ex("Sales and revenues", bar_chart(HIST, label="Sales and revenues"))
             + ex("Operating margin", bar_chart(HIST, label="Operating margin")) + "</div>")

    assum = table(["Driver", "Basis", *FCST], [(r, []) for r in ["Volume growth", "Price realisation", "Operating margin", "Tax rate", "Capital expenditure, % of sales", "Depreciation, % of sales", "Net working capital, % of sales"]], caption="Forecast assumptions")
    s += sec("forecasts", "<p>Forecasts will be built from segment drivers, not a single top-line growth rate. Each assumption will be labelled as "
             "historical, management guidance, external forecast or own judgement.</p>"
             + pending("No assumptions have been approved yet.") + ex("Key assumptions", assum)
             + ex("Revenue, actual and forecast", bar_chart(HIST + FCST, label="Revenue, actual and forecast"), note="Forecast years will be shaded differently from actuals."))

    ufcf = table(["US$ millions", *FCST], [(r, []) for r in ["Revenue (MP&E)", "EBIT", "Less: tax on EBIT", "Add: depreciation and amortisation", "Less: capital expenditure", "Less: change in net working capital", "Unlevered free cash flow", "Discount factor", "Present value"]], caption="Unlevered free cash flow", strong=("Unlevered free cash flow",))
    wacc = table(["Input", "Value", "Basis"], [(r, []) for r in ["Risk-free rate", "Equity risk premium", "Levered beta", "Cost of equity", "Pre-tax cost of debt", "Tax rate", "Debt / (debt + equity)", "WACC"]], caption="Weighted average cost of capital", strong=("WACC",))
    bridge = table(["US$ millions", "Perpetuity growth", "Exit multiple"], [(r, []) for r in ["Present value of forecast cash flows", "Present value of terminal value", "Enterprise value", "Less: debt", "Add: cash", "Value of Financial Products and other adjustments", "Equity value", "Diluted shares (millions)", "Implied value per share (US$)"]], caption="Enterprise to equity value bridge", strong=("Enterprise value", "Equity value", "Implied value per share (US$)"))
    s += sec("dcf", "<p>The planned approach discounts the unlevered free cash flow of the manufacturing business at its weighted average cost of capital, "
             'with both a perpetuity growth and an exit multiple terminal value as a cross-check. See <a href="../methodologies.html#dcf">how a DCF works</a>.</p>'
             + pending("Treatment of Financial Products (separate equity valuation or consolidated) is a methodology decision still to be made.")
             + ex("Unlevered free cash flow", ufcf) + ex("Cost of capital", wacc) + ex("Value bridge", bridge))

    comps = table(["Company", "Reason for selection", "EV / revenue", "EV / EBITDA", "P / E"], [(r, []) for r in ["Peer 1", "Peer 2", "Peer 3", "Peer 4", "Peer 5", "Median", "Mean"]], caption="Trading multiples", strong=("Median",))
    s += sec("comparables", "<p>Peers will be chosen for similar end markets, cyclicality and capital intensity, and multiples put on a consistent calendar basis. "
             "Finance subsidiaries need the same adjustment across the whole set.</p>" + pending("The peer set and market data date have not been approved.")
             + ex("Trading multiples", comps) + ex("EV / EBITDA by company", bar_chart(["Peer 1", "Peer 2", "Peer 3", "Peer 4", "Peer 5"], label="EV to EBITDA by peer")))

    prec = table(["Announced", "Acquirer", "Target", "Rationale", "Enterprise value", "EV / EBITDA"], [("Pending", []) for _ in range(4)], caption="Precedent transactions")
    s += sec("precedents", "<p>Transaction multiples usually include a control premium, and few deals are comparable with a company of Caterpillar's scale. "
             "This method is expected to serve as a reference point, with its weight explained.</p>" + pending("No transactions have been selected.") + ex("Selected transactions", prec))

    s += sec("reconciliation", "<p>The methods will be compared on a per-share basis against the market price on the valuation date. "
             "The conclusion will explain why each method carries the weight it does.</p>"
             + ex("Valuation range by method", football_field(["DCF: perpetuity growth", "DCF: exit multiple", "Trading comparables", "Precedent transactions", "52-week trading range"]),
                  note="US$ per share. Bars appear when an approved model is supplied."))

    rel = ["−100 bp", "−50 bp", "Base", "+50 bp", "+100 bp"]
    s += sec("sensitivity", "<p>The tables show which assumptions move value most. Each cell will be an output of the model, never an interpolation.</p>"
             + ex("WACC and terminal growth", matrix("WACC", rel, "terminal growth rate", rel))
             + ex("WACC and exit multiple", matrix("WACC", rel, "exit EV / EBITDA multiple", ["−2.0x", "−1.0x", "Base", "+1.0x", "+2.0x"]))
             + ex("Revenue growth and operating margin", matrix("revenue growth", ["−200 bp", "−100 bp", "Base", "+100 bp", "+200 bp"], "operating margin", ["−200 bp", "−100 bp", "Base", "+100 bp", "+200 bp"]))
             + ex("Scenarios", table(["Measure", "Downside", "Base", "Upside"], [(r, []) for r in ["Demand cycle", "Revenue, FY2030E", "Operating margin, FY2030E", "Value per share (US$)"]], caption="Scenarios")))

    s += sec("findings", pending("Conclusions will be written after the analysis is complete. The questions below set out what they need to answer.")
             + '<div class="two"><div><h3>Questions to answer</h3><ul class="ruled"><li>Where is Caterpillar in the demand cycle, and what is a mid-cycle margin?</li>'
               '<li>How durable is power generation demand, and what capital does it require?</li><li>How much does aftermarket revenue dampen cyclicality?</li>'
               '<li>How much of the valuation rests on the terminal value?</li></ul></div>'
               '<div><h3>Risks to examine</h3><ul class="ruled"><li>A downturn in construction, mining or energy spending</li><li>Commodity input costs and supplier disruption</li>'
               '<li>Tariffs and foreign exchange</li><li>Credit losses at Cat Financial</li></ul></div></div>')

    docs = "".join(
        f'<li><span>{d["title"]}</span>' + (f'<a href="../documents/{d["file"]}" download>Download</a>' if d["file"] else '<span class="na">Not yet published</span>') + "</li>"
        for d in p["documents"])
    s += sec("documents", f'<ul class="docs">{docs}</ul>')

    toc = "".join(f'<li><a href="#{sid}">{t}</a></li>' for sid, t in SECTIONS)
    head = f"""<div class="band project-band"><div class="wrap project-head">
<div><p class="crumb"><a href="../research.html">Research and valuations</a></p><h1>Caterpillar Inc.</h1>
<p class="lede">Valuation of a cyclical manufacturer with a dealer network, an aftermarket business and its own finance arm.</p>
<p class="head-meta">{status(p["status"])}<span>Industrial machinery</span><span>NYSE: CAT</span></p></div>
<div class="head-art">{art}</div></div></div>"""
    return head + f"""<div class="wrap report"><nav class="toc" aria-label="Contents"><details open><summary>Contents</summary><ol>{toc}</ol></details></nav>
<div class="report-body">{s}</div></div>"""
