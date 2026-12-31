# nelsoninstitutional.com

Static website for Nelson Institutional Analytics, served by GitHub Pages at https://nia.report.
It showcases seven free Power BI dashboards (publish-to-web links):

- IPEDS Data Feedback, peer comparison
- Program Earnings Accountability (PPD:2026)
- Program Portfolio and Market Demand
- Enrollment Market Outlook
- Faculty and Staff Benchmarks
- Institutional Stress Test
- Trajectory: If Nothing Changes

## Editing
All report text, links and screenshots live in the `REPORTS` list in `build.py`. After editing, run

    python build.py

and commit the regenerated `index.html`, `reports/*.html` and `sitemap.xml`. Styles are in `assets/css/site.css`;
images in `assets/img/` (logo files come from `C:\code\stats\brand`: `make_logos.py` builds them from the v2 brand package in
`brand/source` (NIA lettermark; the header and footer use the horizontal logo, `nia-lockup-white.png` in dark mode); favicons,
the touch icon, `icon-512.png`, `og-image.png` and `/favicon.ico` included).

## Domain
`CNAME` holds `nia.report`, the canonical host. DNS for both domains is at Cloudflare:
- Apex `nia.report`: A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (proxied)
- `www.nia.report`: CNAME to `casniki.github.io` (proxied); SSL/TLS mode Full (strict), Always Use HTTPS on
- `nelsoninstitutional.com` and `www.nelsoninstitutional.com`: placeholder AAAA `100::` (proxied) plus a Cloudflare Redirect Rule
  that returns 301 to `https://nia.report` + the same path, preserving the query string. Its MX (Cloudflare Email Routing) and
  TXT records stay in place, so `ken@nelsoninstitutional.com` keeps working.
"Enforce HTTPS" is enabled in the repository's Pages settings.
