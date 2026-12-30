# nelsoninstitutional.com

Static website for Nelson Institutional Analytics, served by GitHub Pages at https://nelsoninstitutional.com.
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
`CNAME` holds `nelsoninstitutional.com`. DNS at the registrar:
- Apex `nelsoninstitutional.com`: A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
  (optional AAAA 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153, 2606:50c0:8003::153)
- `www`: CNAME to `casniki.github.io`
Then enable "Enforce HTTPS" in the repository's Pages settings once the certificate is issued.
