"""Build the static site (index.html and reports/*.html) for nia.report.

Edit the REPORTS list below (links, descriptions, screenshots) and run:  python build.py
GitHub Pages serves the generated HTML directly; commit the output.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://nia.report"
EMAIL = "ken@nelsoninstitutional.com"
YEAR = 2026
DISCLAIMER = ("Independent tools developed by W. Kenneth Nelson, MD, MS. Not affiliated with, endorsed by, or a product of a "
              "university, WICHE, NCES, the U.S. Department of Education, or any other government agency. Data: public U.S. government "
              "sources and WICHE.")

# cache-busting tag for the stylesheet: changes whenever site.css changes, so browsers fetch the new file at once
import hashlib as _hashlib
CSS_VER = _hashlib.sha1((Path(__file__).resolve().parent / "assets" / "css" / "site.css").read_bytes()).hexdigest()[:8]

REPORTS = [
    {
        "slug": "ipeds-data-feedback",
        "eyebrow": "Peer comparison",
        "title": "IPEDS Data Feedback, peer comparison",
        "tagline": "The measures in the NCES Data Feedback Report, for any institution, against the peers you choose.",
        "body": [
            "Enrollment, completions, student aid and net price, retention and graduation, and finance and staffing, each shown as your "
            "institution against the median of a comparison group: the same 2025 Carnegie classification and control by default, peers you "
            "pick, or the comparison group NCES assigned for your Data Feedback Report (2022 to 2025 editions), which reproduces the printed "
            "medians when NCES chose the group.",
            "A scorecard puts 23 headline measures in one table with the difference from the median and your percentile, and the Finance "
            "Ratios page traces revenue, expense, and instruction ratios from fiscal 2017 to 2024.",
            "A Financial Health page approximates the Composite Financial Index and its four ratios from IPEDS finance data (KPMG/Prager "
            "method, seventh-edition conversion values and weights as tabulated by CIC), alongside the federal composite score and Heightened Cash Monitoring status. These are "
            "approximations: audited financial statements are the source of record.",
        ],
        # detail page only (kept off the homepage card so the card stays short)
        "detail_body": [
            "The CFI follows the method in Strategic Financial Analysis for Higher Education (Tahey, Salluzzo, Prager, Mezzina, and Cowen, "
            "7th edition): primary reserve, viability, return on net assets, and net operating revenues, converted to strength factors and "
            "weighted 35/35/20/10 on a scale of -4 to 10, with 3.0 as the Handbook's threshold for financial health. The ratios are built "
            "from IPEDS Finance, the same public-data approach the Council of Independent Colleges has used in its Financial Indicators "
            "Tool since 2007. Because IPEDS doesn't separate the endowment spending distribution from other investment return, a separate "
            "operating-margin measure credits a normalized 4.5 percent payout and flags private institutions with a CFI of 3.0 or higher "
            "whose operations have run a deficit in the latest year and at least one of the two before. Public institutions are shown but "
            "not flagged: their margins carry pension and retiree-health accruals and their endowments are often held by a system or "
            "foundation, so their IPEDS figures aren't comparable. Audited financial "
            "statements remain the source of record; the dashboard's Methodology page gives the formulas, page citations, and a validation "
            "against CIC's published medians.",
        ],
        "chips": ["Every IPEDS institution", "2022–2025 DFRs (collections 2021-22 to 2024-25)", "Finance ratios FY2017–2024"],
        "url": "https://app.powerbi.com/view?r=eyJrIjoiZjQ3NDE4ZGEtMjE4Yy00NTNhLTg0ODYtZTA2YmMzODQ4YTliIiwidCI6IjAwNjU0MWU1LTM4OTctNDcxZC1hZGNhLTg1Nzg4NzM5ODVjNyJ9",
        "start": ("dfr-start.jpg", "Start Here page: pick an institution and year (2024-25, the 2025 DFR); the header shows its approximated CFI and any Heightened Cash Monitoring status, and buttons open each report page."),
        "shot": ("dfr-scorecard.jpg", "IPEDS Data Feedback scorecard for an example university against 88 Carnegie peers."),
        "shot2": ("dfr-finance.jpg", "Finance Ratios page: seven ratio trends, fiscal years 2017 to 2024, with a by-year table."),
        "shot3": ("dfr-health.jpg", "Financial Health page: an example private university's primary reserve ratio against its Carnegie peer median, "
                  "its approximated ratios and CFI by fiscal year, and counts of private institutions whose operating gap is covered by "
                  "reserves or investment return."),
        "pages": ["Scorecard of 23 headline measures", "Enrollment, Completions, Aid & Price, Outcomes",
                  "Pell Outcomes: award and enrollment rates by Pell status", "Finance and Finance Ratios",
                  "Financial Health ratios and FSA/HCM status", "Staff & Libraries: salaries, staff by occupation, and library collection and expenses",
                  "Methodology, and Variables (the IPEDS form lines behind each ratio)"],
        "sources": ["NCES IPEDS Complete Data Files, including the derived variables behind the Data Feedback Report",
                    "NCES Data Feedback Report comparison groups (IPEDS directory files, 2022–2025 DFRs)",
                    "2025 Carnegie Classifications (default comparison groups)",
                    "U.S. Department of Education, Federal Student Aid: financial responsibility composite scores and Heightened Cash "
                    "Monitoring list"],
        "callout": None,
    },
    {
        "slug": "program-earnings",
        "eyebrow": "Program accountability",
        "title": "Program Earnings Accountability (PPD:2026)",
        "tagline": "How each program at a college might fare on the new federal earnings test, in the Department's 2026 data.",
        "body": [
            "Built from the Department of Education's 2026 Program Performance Data, it shows which programs pass or fail ED's earnings test "
            "in this pre-rule data (the test the STATS and Earnings Accountability final rule adopts), and which pass by less than 10% (the report's own at-risk flag), "
            "with each program's benchmark, median debt, and enrollment trends.",
            "Compare against its 30 most similar Carnegie peers (the default) or institutions you pick, see national and state context, and drill into any program for "
            "its 6-digit CIP earnings (the Department's 3-year earnings file), loan delinquency and default, and published program length.",
        ],
        "chips": ["Every program in PPD:2026", "ED release of January 2026", "Earnings in 2024 dollars"],
        "url": "https://app.powerbi.com/view?r=eyJrIjoiY2M4Y2QyOGYtMzkyMS00NGExLWIwOGEtMGY0NTZhZTcxMjQzIiwidCI6IjAwNjU0MWU1LTM4OTctNDcxZC1hZGNhLTg1Nzg4NzM5ODVjNyJ9",
        "start": ("ppd-start.jpg", "Start Here page: pick an institution and filters, then open the overview, test results, or any other page."),
        "shot": ("ppd-overview.jpg", "Program Earnings overview for an example university: programs tested, passing, at risk, and failing."),
        "shot2": ("ppd-benchmark.jpg", "Earnings vs Benchmark page: each tested program's median earnings against its benchmark."),
        "pages": ["Institution Overview and Earnings Test Results", "Earnings vs Benchmark and Peer Comparison",
                  "Enrollment and Aid Trends, Debt and Earnings", "National and State Context, Benchmarks, Program Drillthrough, Data Dictionary"],
        "sources": ["U.S. Department of Education, 2026 Program Performance Data (PPD:2026) and Variable Codebook",
                    "ED's 3-year program earnings file (6-digit CIP), delinquency and default supplement, and RISE program-length data",
                    "Carnegie Peer Scorer, 2025 Carnegie Classifications (default comparison peers)",
                    "STATS and Earnings Accountability final rule, 91 FR 40136 (July 1, 2026)"],
        "callout": "These are the Department's informational data for rulemaking, not the final data it will use to apply the rule.",
    },
    {
        "slug": "program-market",
        "eyebrow": "Academic programs",
        "title": "Program Portfolio and Market Demand",
        "tagline": "Which programs are growing, what share of the market a college holds, and where the jobs are.",
        "body": [
            "Every program (4-digit CIP code and award level) at every institution, 2014-15 to 2024-25: growth against the same program in "
            "its state and nationally, its share of each market, and the other institutions in the state that confer it.",
            "Each program links to the occupations it prepares for, with projected employment change, annual openings, and wages nationally "
            "(BLS) or for the institution's state, and an opportunity scan of programs its peers offer, or its state confers, that the institution does not.",
        ],
        "chips": ["Every IPEDS institution", "Awards 2014-15 to 2024-25", "National projections to 2035"],
        "url": "https://app.powerbi.com/view?r=eyJrIjoiZjE2ZWViMzUtNDJlYy00NGM4LWJjOGUtYmRkNDU2MDZmZGUzIiwidCI6IjAwNjU0MWU1LTM4OTctNDcxZC1hZGNhLTg1Nzg4NzM5ODVjNyJ9",
        "start": ("pm-start.jpg", "Start Here page: pick an institution; the header shows its awards and five-year change, and buttons open the portfolio questions and every page."),
        "shot": ("pm-portfolio.jpg", "Portfolio overview for an example university: four question tiles (supply, market position, job demand, opportunity), awards by field, and a ten-year index."),
        "shot2": ("pm-growth.jpg", "Program Growth page: each program's five-year change against the national change, with a program table."),
        "pages": ["Portfolio overview", "Program Growth and Market Share", "Job Demand for linked occupations",
                  "Opportunity Scan, Program Detail, Methodology, and Coverage"],
        "sources": ["NCES IPEDS Completions and programs offered; CIP 2010-to-2020 and CIP-to-SOC crosswalks",
                    "BLS Employment Projections and Occupational Employment and Wage Statistics", "Projections Central state projections",
                    "U.S. Department of Education Program Performance Data (earnings link)"],
        "callout": "Occupation links are approximate and projections are forecasts: a starting point for program review, not a recommendation.",
    },
    {
        "slug": "market-outlook",
        "eyebrow": "Enrollment outlook",
        "title": "Enrollment Market Outlook",
        "tagline": "Where a college's first-year students come from, and how those states' high-school graduating classes are projected to change.",
        "body": [
            "State-by-state residence of each institution's first-time undergraduates (IPEDS, fall 2024, or fall 2022 and 2024 pooled) is "
            "weighted against WICHE's projections of high-school graduates to 2041, giving a demographic exposure figure for each horizon "
            "from the class of 2023: 2028, 2033, and 2041.",
            "Compare it with the peer median and the nation, see the contribution of every source state, track how the source mix has "
            "shifted since fall 2014, and see an adult-learner view of the 25-to-44 population in the institution's home state (the only "
            "figure for institutions with too few first-year students).",
        ],
        "chips": ["5,356 institutions with fall 2024 residence data", "WICHE 11th edition", "Projections to 2041"],
        "url": "https://app.powerbi.com/view?r=eyJrIjoiZTZlZGQ4ZmUtZmQ4Ni00ZjRlLWFkM2UtNzkwYmMzNWY5YzJhIiwidCI6IjAwNjU0MWU1LTM4OTctNDcxZC1hZGNhLTg1Nzg4NzM5ODVjNyJ9",
        "start": ("mo-start.jpg", "Start Here page: pick an institution; the header shows its ten-year demographic exposure and tier, and buttons open the four questions and every page."),
        "shot": ("mo-overview.jpg", "Enrollment Market Outlook overview for an example university: four question tiles (where students come from, how the pool changes, demographic exposure and tier, peers and nation), top source states, and the adult-learner view."),
        "shot2": ("mo-pool.jpg", "Pool Projections page: projected high-school graduates in the five largest source states and the nation, 2023 = 100."),
        "pages": ["Overview: demographic exposure and tier", "Source States and Pool Projections", "Peer Comparison and Trend",
                  "Methodology"],
        "sources": ["WICHE, Knocking at the College Door, 11th edition (December 2024)",
                    "NCES IPEDS Fall Enrollment, residence of first-time undergraduates", "U.S. Census Bureau population estimates (adult view)"],
        "callout": "A projection of the high-school graduate pool, not an enrollment forecast.",
    },
    {
        "slug": "faculty-staff",
        "eyebrow": "Staffing and salaries",
        "title": "Faculty and Staff Benchmarks",
        "tagline": "Staffing structure, ten-year headcount growth, and faculty salaries by rank, all benchmarked against peers.",
        "body": [
            "Full-time staff in four groups (instructional; research and public service; student-facing support; management and "
            "administrative support), with other operations shown separately, from 2014 to 2024: the mix, the growth of instructional "
            "versus management and administrative staff, and key ratios against the peer and national sector medians.",
            "Average salaries by rank, equated to a 9-month contract, in current or real dollars, with the institution's percentile among "
            "peers and the gap between women's and men's pay at each rank.",
        ],
        "chips": ["Every IPEDS institution", "Staff 2012-2024", "Salaries through 2024-25"],
        "url": "https://app.powerbi.com/view?r=eyJrIjoiNDcxOWU0YTUtMGI1OS00OTJjLWE5ZTAtZmNmZGRkZjNmZDc2IiwidCI6IjAwNjU0MWU1LTM4OTctNDcxZC1hZGNhLTg1Nzg4NzM5ODVjNyJ9",
        "start": ("fs-start.jpg", "Start Here page: pick an institution; the header shows FTE students per instructor and professor salary, and buttons open the four questions and every page."),
        "shot": ("fs-overview.jpg", "Faculty and Staff overview for an example university: four question tiles (FTE students per instructor, management per instructional staff, tenure-track share, professor salary), each against the peer median."),
        "shot2": ("fs-growth.jpg", "Staffing Growth page: instructional and management headcount indexed to 2014, against the peer and national sector medians."),
        "pages": ["Overview", "Staffing Mix and Staffing Growth", "Salaries by Rank", "Peer Comparison and Methodology"],
        "sources": ["NCES IPEDS Human Resources (employees by assigned position; instructional staff salaries)",
                    "NCES IPEDS 12-month and Fall Enrollment", "BLS Consumer Price Index (CPI-U)"],
        "callout": "Institutions that report medical-school staff are flagged on every analysis page: their staffing mix is not comparable with "
                   "institutions without one.",
    },
    {
        "slug": "stress-test",
        "eyebrow": "Market position",
        "title": "Institutional Stress Test",
        "tagline": "Four market-position signals (three for for-profits) for every U.S. college, territories included, that enrolls "
                   "first-time, full-time undergraduates, measured against its national sector.",
        "body": [
            "New students, retention, market price, and external support, each tracked over up to ten years (price and finance through "
            "2023-24). Every indicator is compared with institutions in the same sector nationally (first-year cohorts of 50 or more; the three less-than-2-year sectors "
            "share one group); the stress score gives 2 points for each indicator in the bottom 10% (Warning) and 1 for the bottom 20% (Alert).",
            "Pick an institution to see its score, the data year behind each indicator, a peer heatmap for its comparison group, and the "
            "financial context: discount rate, tuition dependency, total margin, months of unrestricted reserves and, for private "
            "institutions, the federal (FSA) composite score.",
            "A Stress vs Strength page plots market stress against an approximated Composite Financial Index (CFI) from this site's IPEDS "
            "Data Feedback dashboard: two separate measures, never blended into one score. It also traces your five-year path and marks "
            "private institutions whose operating gap is being covered by reserves or investment return.",
        ],
        "chips": ["5,406 institutions", "Fall 2014–2024", "NCES IPEDS · FSA · BLS"],
        "url": "https://app.powerbi.com/view?r=eyJrIjoiZDg4N2M2YTctZjFiZS00NTIxLTk5ZmQtOWFkZjEyNmZiMjU5IiwidCI6IjAwNjU0MWU1LTM4OTctNDcxZC1hZGNhLTg1Nzg4NzM5ODVjNyJ9",
        "start": ("stress-start.jpg", "Start Here page: pick an institution; the header shows its stress tier and score, and buttons open the Overview with its four questions and each main page."),
        "shot": ("stress-overview.jpg", "Institutional Stress Test overview for an example university: stress score 0 of 8, Stable, with a question tile for each of the four indicators."),
        "shot2": ("stress-marketprice.jpg", "Market Price page: market price index against the national Alert and Warning lines, with discount rate and tuition dependency."),
        "shot3": ("stress-svs.jpg", "Stress vs Strength page: an example private university's stress score against its approximated CFI, "
                  "among its Carnegie peers and the national sector, with quadrant counts and its five-year path. Ringed points mark private "
                  "institutions whose operating gap is covered by reserves or investment return."),
        "pages": ["Overview: stress score and the four indicators", "New Students, Retention, Market Price, External Support",
                  "Peer Heatmap for the comparison group", "Stress vs Strength: stress score against approximated CFI",
                  "Methodology (with flagged reporting breaks and a look-back at institutions that later closed), Limitations and Sources, "
                  "and Coverage of who is scored"],
        "sources": ["NCES IPEDS Complete Data Files (Fall Enrollment, Admissions, Institutional Characteristics, Student Financial Aid, Finance)",
                    "U.S. Department of Education, FSA Financial Responsibility Composite Scores", "BLS Consumer Price Index (CPI-U)",
                    "KPMG; Prager, Sealy & Co.; Attain, Strategic Financial Analysis for Higher Education, 7th edition (CFI, via this "
                    "site's IPEDS Data Feedback dashboard)"],
        "callout": "Stress signals only: not a measure of closure risk and not a prediction. Method adapted from Zemsky, Shaman, and "
                   "Baldridge, The College Stress Test (Johns Hopkins University Press, 2020).",
    },
    {
        "slug": "trajectory",
        "eyebrow": "Forward baselines",
        "title": "Trajectory: If Nothing Changes",
        "tagline": "Where institutions in your stress tier, CFI band, or quadrant stood one to five years later, closures and mergers "
                   "included; a constant-share enrollment baseline to 2041; and reserve runway at the current operating gap.",
        "body": [
            "Transition tables pooled from past years show where institutions in each stress tier, CFI band, and Stress vs Strength "
            "quadrant were 1, 3, and 5 years later (1 and 3 for the CFI and quadrant tables), including those that closed or merged. An enrollment baseline holds each source "
            "state's share constant against WICHE's projections, beside the institution's own share trend. A runway page computes years "
            "until the primary reserve falls below 0.40 and the CFI below 3.0 if the operating gap persists. Baselines under stated "
            "assumptions and observed history, not predictions; no page ranks institutions on a forward-looking measure.",
        ],
        # detail page only: the About and limitations box from the dashboard's Start Here page
        "about": [
            "Not a forecasting model. Every input comes from the other Nelson Institutional Analytics reports: stress tiers, quadrants, and "
            "retention from the Stress Test; the CFI and financial ratios from the IPEDS Data Feedback Report; source-state shares and "
            "WICHE projections from Market Outlook.",
            "Data years: stress tiers fall 2015 to 2024; financial ratios fiscal years 2017 to 2024 (CFI from 2018: return on net assets "
            "needs the prior year); residence fall 2014 to 2024 (even years); WICHE 11th edition (December 2024), projections to 2041.",
            "CFI and quadrant tables start in 2021: the financial history covers institutions still reporting in 2021 or later, so "
            "earlier starts would miss most closures.",
            "No page ranks institutions on a forward-looking measure, and there is no peer comparison here: peer context is in the "
            "other reports.",
        ],
        "chips": ["Transitions 2015 to 2024", "Baseline to 2041", "Inputs from three other reports"],
        "url": "https://app.powerbi.com/view?r=eyJrIjoiZTBhNTg0MmYtY2I3Yy00NmZkLTkzMTQtMjQ2ZWY2NTM4NWJkIiwidCI6IjAwNjU0MWU1LTM4OTctNDcxZC1hZGNhLTg1Nzg4NzM5ODVjNyJ9",
        "start": ("tr-start.jpg", "Start Here page: pick an institution; the header shows its stress tier, CFI, and runway at the current gap, "
                  "and buttons open the three pages and the methodology."),
        "shot": ("tr-transitions.jpg", "Where Institutions Went page for an example private university: stress-tier, CFI-band, and quadrant "
                 "transition tables for its sector with its current row highlighted, its own path, and a plain-language reading of its row in each table."),
        "shot2": ("tr-runway.jpg", "Runway page: years until the primary reserve falls below 0.40 and the CFI below 3.0 at the current "
                  "operating gap, with actual primary reserve from fiscal 2017 and CFI from fiscal 2018, and the projection under the stated "
                  "assumptions."),
        "pages": ["Where Institutions Went: transition tables for stress tier, CFI band, and quadrant, and the institution's own path",
                  "Enrollment Baseline: constant-share first-year baseline to 2041, share trend, and a stylized headcount",
                  "Runway: years to a 0.40 primary reserve and a 3.0 CFI at the current gap, with what-if gaps",
                  "Methodology and sources"],
        "sources": ["This site's Institutional Stress Test, IPEDS Data Feedback, and Enrollment Market Outlook dashboards (every input)",
                    "NCES IPEDS Complete Data Files, through those dashboards",
                    "WICHE, Knocking at the College Door, 11th edition (December 2024)",
                    "Zemsky, Shaman, and Baldridge (2020); KPMG/Prager Handbook, 7th edition; Tandberg, SHEEO (2018)",
                    "U.S. Census Bureau population estimates, through Market Outlook (adult-learner view)"],
        "callout": "Baselines under stated assumptions and observed history, not predictions. Transition tables are observed frequencies "
                   "in past data, not probabilities for any institution.",
    },
]


def head(title, desc, path, depth):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/assets/img/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{up}assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{up}assets/img/favicon-16.png">
<link rel="apple-touch-icon" href="{up}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,600;1,8..60,700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/css/site.css?v={CSS_VER}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{up}index.html" aria-label="Nelson Institutional Analytics, home">
      <picture><source srcset="{up}assets/img/nia-lockup-white.png" media="(prefers-color-scheme: dark)"><img src="{up}assets/img/nia-lockup.png" alt="" width="293" height="52"></picture>
    </a>
    <nav class="nav" aria-label="Main">
      <a href="{up}index.html#dashboards">Dashboards</a>
      <a href="{up}index.html#questions">Questions</a>
      <a href="{up}index.html#how">How it works</a>
      <a href="{up}index.html#about">About</a>
      <a href="{up}index.html#contact">Contact</a>
    </nav>
  </div>
</header>
"""


def foot(depth):
    up = "../" * depth
    return f"""<footer class="site-footer">
  <div class="wrap">
    <img src="{up}assets/img/nia-lockup.png" alt="Nelson Institutional Analytics" width="260">
    <div>
      <p>{escape(DISCLAIMER)}</p>
      <p>&copy; {YEAR} W. Kenneth Nelson. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
</footer>
</body>
</html>
"""


def ext(url, label, cls="btn btn-primary"):
    if not url:   # report not published yet: a visibly disabled button, never a dead link
        return f'<span class="{cls}" aria-disabled="true" style="opacity:.55;cursor:default">Link coming soon</span>'
    return (f'<a class="{cls}" href="{escape(url)}" target="_blank" rel="noopener">{escape(label)} '
            f'<span aria-hidden="true">&#8599;</span><span class="skip-text" style="position:absolute;left:-9999px">(opens in a new tab)</span></a>')


# "What makes it different": six cards, each with a simple inline line icon (24x24, stroke = currentColor)
_SVG = ('<svg class="icon" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{}</svg>')
DIFFERENT = [
    ('<path d="M12 3 3 7.5 12 12l9-4.5L12 3z"/><path d="m3 12 9 4.5 9-4.5"/><path d="m3 16.5 9 4.5 9-4.5"/>',
     "Assembly, not access.",
     "The data is public. The work is turning dozens of files with three accounting forms and mismatched calendars into one view. "
     "That work is done here, once, for everyone."),
    ('<circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A4.5 4.5 0 0 1 21 18.5"/>',
     "Peers you choose.",
     "Every peer-comparison dashboard starts from a Carnegie default (the same classification and control, or for program earnings "
     "the 30 most similar institutions) and lets you pick your own group. "
     "The peer choice is the analysis."),
    ('<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5v-15z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H20v3H6.5"/><path d="M8.5 7.5h7M8.5 11h5"/>',
     "Published methods.",
     "The stress test follows Zemsky, Shaman, and Baldridge; the financial ratios follow the KPMG/Prager Handbook with constants cited "
     "by page and a validation against CIC's published medians. Nothing proprietary, nothing blended."),
    ('<path d="M3 3v18h18"/><path d="m6.5 15 4-5 3 3 5-6.5"/><path d="M6.5 18.5h4.5l3-2.5h4.5" stroke-dasharray="2 2.2"/>',
     "Leading and lagging, side by side.",
     "Market signals that move first and balance-sheet ratios that move later are shown together and never collapsed into one score."),
    ('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
     "Gaps shown, not hidden.",
     "When a program is suppressed, a cohort is too small, or a balance sheet is reported at the system level, the dashboard says so "
     "rather than guessing."),
    ('<path d="M20.5 11A8.5 8.5 0 0 0 5.2 6.2L3.5 8"/><path d="M3.5 3.5V8H8"/><path d="M3.5 13a8.5 8.5 0 0 0 15.3 4.8l1.7-1.8"/><path d="M20.5 20.5V16H16"/>',
     "Refreshed with each release.",
     "Rebuilt as NCES, the Department of Education, BLS, and WICHE publish, with the data year beside every figure."),
]


# "Questions you can finally answer": seven cards, each linking to its dashboard card (anchor ids in ANCHOR)
ANCHOR = {"ipeds-data-feedback": "dfr", "program-earnings": "earnings", "program-market": "program-market",
          "market-outlook": "outlook", "faculty-staff": "faculty", "stress-test": "stress", "trajectory": "trajectory"}
QUESTIONS = [
    ("Ever wanted to pull up an institution's Data Feedback Report and set it beside five schools you chose, instead of the "
     "Carnegie group NCES picked for you?",
     "The Data Feedback Report's measures for every IPEDS institution, plus the financial-health ratios the printed report leaves out, against any "
     "peer group you build.", "IPEDS Data Feedback, peer comparison", "dfr"),
    ("Ever wondered which of your programs pass the new federal earnings test, and how your peers fare on the same programs?",
     "Pass, fail, or not tested for every program (4-digit CIP code and credential level) in the Department's 2026 Program Performance "
     "Data, with earnings against the benchmark, median debt, and enrollment trends.", "Program Earnings Accountability", "earnings"),
    ("Ever needed to know whether a program you're thinking of launching is growing anywhere, and whether anyone is hiring its "
     "graduates?",
     "Every program (4-digit CIP code and award level) at every institution since 2014-15, its growth against state and nation, its "
     "market share, and the occupations it feeds with BLS and state projections and wages.", "Program Portfolio and Market Demand", "program-market"),
    ("Ever been asked by a trustee what the demographic cliff means for your campus specifically?",
     "Your actual source states, weighted against WICHE's projections of high-school graduates to 2041, in one exposure figure "
     "against peers and the nation.", "Enrollment Market Outlook", "outlook"),
    ("Ever had the administrative bloat argument with nothing but anecdotes?",
     "Ten years of instructional versus administrative headcount, FTE students per instructor, and tenure-track share, plus this "
     "year's salaries by rank and a professor salary trend, against anyone you choose.", "Faculty and Staff Benchmarks", "faculty"),
    ("Ever wanted market stress and financial strength on the same chart, instead of in two separate consultant reports?",
     "A Zemsky-method stress score beside a KPMG/Prager-method CFI, never blended, with the method printed next to the result. "
     "Stress signals, not predictions.", "Institutional Stress Test", "stress"),
    ("Ever asked what happens if nothing changes?",
     "Where institutions like yours went in past years, your first-year class at constant share through 2041, and how many years the "
     "primary reserve falls below 0.40 at the current operating gap.", "Trajectory: If Nothing Changes", "trajectory"),
]


def question_cards():
    return "".join(f'''
      <li class="q-card">
        <span class="q-num" aria-hidden="true">{i:02d}</span>
        <h3>{escape(q)}</h3>
        <p>{escape(a)}</p>
        <a class="q-tag" href="#{anchor}">{escape(tag)} <span aria-hidden="true">&#8595;</span></a>
      </li>''' for i, (q, a, tag, anchor) in enumerate(QUESTIONS, start=1))


def icon_cards():
    return "".join(f'''
      <div class="feature icon-card">{_SVG.format(svg)}<h3>{escape(title)}</h3><p>{escape(text)}</p></div>'''
                   for svg, title, text in DIFFERENT)


def index():
    cards = []
    for r in REPORTS:
        body = "".join(f"<p>{escape(p)}</p>" for p in r["body"])
        chips = "".join(f"<li>{escape(c)}</li>" for c in r["chips"])
        # Start Here plus the first two page screenshots, stacked to fill the image panel beside the text (phones show the first)
        shots = "".join(f'<img src="assets/img/{r[k][0]}" alt="{escape(r[k][1])}" loading="lazy" width="1600" height="863">'
                        for k in ("start", "shot", "shot2") if r.get(k))
        # card id = the short anchor the Questions cards link to; the old slug id stays as an alias for existing links
        alias = f'<span id="{r["slug"]}" class="anchor-alias"></span>' if ANCHOR[r["slug"]] != r["slug"] else ""
        cards.append(f"""
    <article class="report" id="{ANCHOR[r['slug']]}">{alias}
      <div class="shot">{shots}</div>
      <div class="report-body">
        <p class="eyebrow">{escape(r['eyebrow'])}</p>
        <h3>{escape(r['title'])}</h3>
        <p class="tagline">{escape(r['tagline'])}</p>
        {body}
        <ul class="chips" aria-label="Coverage">{chips}</ul>
        <div class="btns">
          {ext(r['url'], 'Open the dashboard')}
          <a class="btn btn-ghost" href="reports/{r['slug']}.html">Details and embedded view</a>
        </div>
      </div>
    </article>""")
    html = head("Nelson Institutional Analytics | Free higher-education dashboards",
                "Free, public higher-education dashboards that put any U.S. college or university in context: market stress, peer comparison, program earnings "
                "and demand, enrollment outlook, and staffing, built from public data.", "", 0)
    html += f"""<main id="main">
<section class="hero">
  <div class="wrap">
    <p class="eyebrow hero-eyebrow">Free dashboards for higher education · IPEDS · ED Program Performance Data · WICHE · BLS</p>
    <h1>Put any college in context, <em>with the data the government already publishes.</em></h1>
    <p class="lead">Seven free dashboards that assemble public higher-education data for every U.S. institution: peer comparison,
    program earnings and demand, the enrollment market ahead, staffing and salaries, market stress beside financial strength, and
    what happens if nothing changes.</p>
    <div class="btns">
      <a class="btn btn-primary" href="#dashboards">Open the dashboards</a>
      <a class="btn btn-ghost" href="#how">How it works</a>
    </div>
    <ul class="stats" aria-label="At a glance">
      <li><span class="stat-num">5,800+</span><span class="stat-label">Institutions</span></li>
      <li><span class="stat-num">209,000</span><span class="stat-label">Programs in ED's earnings data</span></li>
      <li><span class="stat-num">2012 to 2041</span><span class="stat-label">History to projection</span></li>
      <li><span class="stat-num">50</span><span class="stat-label">states, DC, and the territories</span></li>
    </ul>
  </div>
</section>

<section id="questions" aria-labelledby="questions-title">
  <div class="wrap">
    <h2 id="questions-title">Questions you can finally answer without a project.</h2>
    <p class="section-lead">Each dashboard starts from a question a president, provost, trustee, or IR director has asked out loud.
    Each one ends in a chart you can put in front of a board.</p>
    <ol class="q-grid">{question_cards()}
    </ol>
  </div>
</section>

<section id="different">
  <div class="wrap">
    <h2>What makes it different</h2>
    <div class="icon-grid">{icon_cards()}
    </div>
  </div>
</section>

<section id="how" class="band-tint">
  <div class="wrap">
    <h2>From institution name to board slide in three steps</h2>
    <ol class="steps">
      <li><span class="step-num" aria-hidden="true">1</span><h3>Pick an institution.</h3><p>Type the name; every page fills in with
      its data and its default Carnegie peers.</p></li>
      <li><span class="step-num" aria-hidden="true">2</span><h3>Choose the comparison.</h3><p>Keep the default group, pick your own
      peers, or compare against the national sector. Set the base year and award level where they apply.</p></li>
      <li><span class="step-num" aria-hidden="true">3</span><h3>Read, cite, share.</h3><p>Every figure shows its data year, and every
      dashboard has a Methodology page or data dictionary with sources and formulas. Screenshot or print a page for a cabinet or board, or send the link.</p></li>
    </ol>
    <ul class="stats" aria-label="By the numbers">
      <li><span class="stat-num">23</span><span class="stat-label">Scorecard measures</span></li>
      <li><span class="stat-num">4</span><span class="stat-label">Market-stress indicators</span></li>
      <li><span class="stat-num">3</span><span class="stat-label">Projection horizons</span></li>
      <li><span class="stat-num">1 click</span><span class="stat-label">To a peer group</span></li>
    </ul>
  </div>
</section>

<section id="who">
  <div class="wrap">
    <h2>Who they're for</h2>
    <p class="who-text">Presidents, provosts, and trustees who want to see their institution next to the ones they measure themselves against.
    Institutional research offices that need a peer comparison today, not next quarter. Accreditation liaisons preparing a self-study.
    Anyone, including students, journalists, and policy staff, who wants to see how a college compares.</p>
  </div>
</section>

<section id="dashboards">
  <div class="wrap">
    <h2>Dashboards</h2>
    <p class="section-lead">Each dashboard covers every institution in its source data and opens in your browser; no account or download
    needed. Screenshots show example universities.</p>
    <div class="reports">{''.join(cards)}
    </div>
  </div>
</section>

<section id="about">
  <div class="wrap about">
    <div class="bio">
      <img class="headshot" src="assets/img/ken-nelson.jpg" alt="W. Kenneth Nelson" width="160" height="160" loading="lazy">
      <div>
        <h2>Built by W. Kenneth Nelson, MD, MS</h2>
        <p>Ken Nelson is Director of Institutional Effectiveness at Loma Linda University and has been a faculty member in the School of
        Allied Health Professions for 19 years. He is the university's Accreditation Liaison Officer to the WASC Senior College and
        University Commission and its IPEDS keyholder, coordinating reporting across roughly twenty programmatic accreditors. He built
        WSCUC's original Key Indicators Dashboard, the peer-comparison tool the Commission provides to its member institutions, and is a
        graduate of WSCUC's Assessment Leadership Academy.</p>
        <p>He is known in higher education for data visualization and has presented nationally and in Australasia, including workshops
        for Microsoft Higher Education, on turning institutional data into evidence for accreditation, planning, and governance. Before
        Loma Linda he spent 25 years as medical director of a health education nonprofit, leading international health education
        initiatives. He holds a Doctor of Medicine and a Master of Science in Health Professions Education.</p>
        <p>He also works with individual institutions on peer analysis, accreditation evidence, and dashboard development.</p>
        <p>Nelson Institutional Analytics is an independent project. Across its seven dashboards there are 65 pages and about 19.2 million
        rows of public data. The dashboards are free to use and share. They are not affiliated with or endorsed by any university or
        government agency, and they describe patterns in public data rather than making predictions about any institution.</p>
      </div>
    </div>
    <div class="contact-card" id="contact">
      <h2 style="font-size:24px">Contact</h2>
      <p>Questions, corrections, ideas for a new dashboard, or help applying these to your institution:</p>
      <p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
</section>

<section class="cta-band" aria-labelledby="cta-title">
  <div class="wrap">
    <h2 id="cta-title">Ready to see your institution?</h2>
    <p>Open any dashboard, type the name, and compare. No account, no download.</p>
    <a class="btn btn-light" href="#dashboards">Open the dashboards</a>
  </div>
</section>
</main>
"""
    html += foot(0)
    (ROOT / "index.html").write_text(html, encoding="utf-8")


def detail(r):
    body = "".join(f"<p>{escape(p)}</p>" for p in r["body"] + r.get("detail_body", []))
    pages = "".join(f"<li>{escape(p)}</li>" for p in r["pages"])
    src = "".join(f"<li>{escape(p)}</li>" for p in r["sources"])
    chips = "".join(f"<li>{escape(c)}</li>" for c in r["chips"])
    callout = f'<p class="callout">{escape(r["callout"])}</p>' if r["callout"] else ""
    s0 = r.get("start")   # Start Here screenshot, full width at the top of the gallery
    shot0 = (f'\n    <figure class="wide"><img src="../assets/img/{s0[0]}" alt="{escape(s0[1])}" loading="lazy" width="1600" height="863">\n'
             f'      <figcaption>{escape(s0[1])}</figcaption></figure>') if s0 else ""
    s3 = r.get("shot3")   # optional third screenshot, full width under the first two
    shot3 = (f'\n    <figure class="wide"><img src="../assets/img/{s3[0]}" alt="{escape(s3[1])}" loading="lazy" width="1600" height="863">\n'
             f'      <figcaption>{escape(s3[1])}</figcaption></figure>') if s3 else ""
    embed = (f'''<div class="embed">
    <iframe title="{escape(r['title'])} dashboard" src="{escape(r['url'])}" loading="lazy" allowfullscreen></iframe>
  </div>
  <p class="embed-note">Use the dashboard here, or {ext(r['url'], 'open it full screen', 'inline')}. Pick an institution in the
  left panel to begin.</p>''' if r["url"] else '<p class="embed-note">The embedded dashboard will appear here when it is published.</p>')
    about = r.get("about")
    about = ('<h2>About and limitations</h2><ul>' + "".join(f"<li>{escape(p)}</li>" for p in about) + "</ul>") if about else ""
    html = head(f"{r['title']} | Nelson Institutional Analytics, higher-education dashboards", r["tagline"], f"reports/{r['slug']}.html", 1)
    html += f"""<main id="main">
<div class="wrap">
  <p class="crumbs"><a href="../index.html#dashboards">&larr; All dashboards</a></p>
  <div class="detail-head">
    <p class="eyebrow">{escape(r['eyebrow'])}</p>
    <h1>{escape(r['title'])}</h1>
    <p class="tagline" style="font-size:20px;color:var(--muted);margin:0 0 14px">{escape(r['tagline'])}</p>
    <ul class="chips" aria-label="Coverage">{chips}</ul>
  </div>
  {embed}
  <div class="detail-info">
    <div class="side">
      <h2>What it shows</h2>
      {body}
      {callout}{about}
    </div>
    <div class="side">
      <h2>Pages</h2>
      <ul>{pages}</ul>
      <h2>Sources</h2>
      <ul>{src}</ul>
      {ext(r['url'], 'Open the dashboard')}
    </div>
  </div>
  <div class="gallery">{shot0}
    <figure><img src="../assets/img/{r['shot'][0]}" alt="{escape(r['shot'][1])}" loading="lazy" width="1600" height="863">
      <figcaption>{escape(r['shot'][1])}</figcaption></figure>
    <figure><img src="../assets/img/{r['shot2'][0]}" alt="{escape(r['shot2'][1])}" loading="lazy" width="1600" height="863">
      <figcaption>{escape(r['shot2'][1])}</figcaption></figure>{shot3}
  </div>
</div>
</main>
"""
    html += foot(1)
    (ROOT / "reports" / f"{r['slug']}.html").write_text(html, encoding="utf-8")


def sitemap():
    urls = [f"{SITE}/"] + [f"{SITE}/reports/{r['slug']}.html" for r in REPORTS]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    (ROOT / "reports").mkdir(exist_ok=True)
    index()
    for r in REPORTS:
        detail(r)
    sitemap()
    print("built index.html,", len(REPORTS), "report pages, sitemap.xml, robots.txt")
    for r in REPORTS:
        if not r["url"]:
            print(f"WARNING: {r['slug']} has no publish-to-web URL yet; its buttons read 'Link coming soon'.")
