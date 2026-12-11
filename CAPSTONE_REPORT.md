# Capstone portfolio implementation report

## A. Changes implemented

1. **Hero:** Preserved the headline, original headshot, layout, and four professional focus areas. Updated the professional statement and selected-work/contact actions. Resume detail link becomes a shared PDF download action once a real PDF is supplied.
2. **About & Approach:** Replaced the copy with the supplied text; retained the headline and People / Process / Systems framework.
3. **Skills & Capabilities:** Added the exact supplied hard-skill groups, soft skills, languages, and named ChatGPT/Claude tools, without proficiency percentages.
4. **Selected Work:** Added five business case studies, led by HopeWork. Each includes Bottom Line, Role, Approach, Outcome, source, status, skills, and a labeled illustrative process diagram. HopeWork prominently distinguishes five-week early delivery, 145 *planned* labor hours, and four team members. Other details expand using native accessible disclosures. Snow's 20% result remains flagged for final verification.
5. **Technical Archive:** Preserved all seven earlier projects, images, descriptions and existing links within an expandable secondary collection. No individual project external links existed in the source; the existing professional GitHub link is preserved.
6. **Experience & Education:** Grouped all three e2i roles, preserved the intentional November–December overlap, added the specified accomplishments, UNESCO collaboration, teaching and City Oil experience, official dates, degrees and GPAs.
7. **Resume:** Added the document section, centralized configuration, Google Docs ID/export generation and an explicit public-export helper that creates a reliable local PDF. Missing PDFs render an honest pending state rather than a broken link.
8. **Certifications & Involvement:** Added the five supplied involvement entries and an extensible credential data list. No credentials were invented.
9. **Testimonials:** Added reusable one-to-three testimonial rendering and documented outreach rendering, including redacted screenshots. Displays an explicit incomplete state until authentic information is supplied.
10. **Future Goals:** Added the supplied five-year direction and three career focus areas.
11. **Contact & Personal Interests:** Updated opportunity statement, recruiter ask, email/location/social links, existing professional photograph, and all five interests.
12. **Shared behavior:** Updated section numbering, anchors, grouped active navigation, metadata and social image. Retained typography, neutral colors, responsive menu, transitions, scrolling, reduced-motion support and native progressive enhancement.
13. **Deployment:** Added a dependency-free static generation/check/publish workflow and explicit Netlify settings. No framework, runtime package, or image-generation dependency was introduced. Production commit and push are now authorized with testimonials pending.

## B. Files modified

Modified: `index.html`, `styles.css`, `script.js`, `.gitignore`.

Created:

- `content/portfolio.json` — centralized editable facts and configuration.
- `content/index.template.html` — stable page template and existing content structure.
- `content/technical-archive.html` — retained original project markup.
- `tools/build.py` — static HTML generation and configuration validation.
- `tools/check.py` — HTML nesting, anchors, assets, structure and syntax checks.
- `tools/prepare_resume.py` — optional public Google Docs PDF export to local file.
- `tools/publish.py` — clean static bundle, including referenced nested assets.
- `netlify.toml` — production build, publish directory and PDF attachment header.
- `PORTFOLIO_GUIDE.md` — editing, evidence schemas, resume setup and deployment instructions.
- `CAPSTONE_REPORT.md` — this report.

Generated `dist/` is ignored by Git. Original photography and technical project image files are untouched.

## C. Assignment compliance audit

COMPLETE means implemented from supplied facts and checked locally; it does not certify facts independently or imply a production deployment occurred.

| # | Mandatory requirement | Status | Evidence or remaining step |
|---|---|---|---|
| 1 | Professional interview-appropriate headshot | COMPLETE | Existing professional portrait retained; no replacement or AI image. |
| 2 | At least nine sections | COMPLETE | Ten ordered top-level sections. Resume downloads are complete; authentic testimonial evidence remains pending. |
| 3 | Three to five primary showcases | COMPLETE | Five professional case studies. |
| 4 | At least two based on real professional work | COMPLETE | HopeWork and Snow College, plus supplied e2i/FinTech work. |
| 5 | Meaningful visual for every showcase | COMPLETE | Five labeled illustrative process diagrams. These are not project artifacts; approved screenshots/documents remain requested. Confirm instructor acceptance if actual artifacts are expected. |
| 6 | Numerical outcomes for two required real-work projects | NEEDS VERIFICATION | HopeWork five weeks early; Snow 20% is explicitly pending your final verification. 145 hours is planned scope, not a measured outcome. |
| 7 | Teamwork, leadership, team size and individual responsibility | COMPLETE | HopeWork's verified four-person team and individual PM duties; responsibilities described for each project. Other team sizes are unknown. |
| 8 | At least two involvement/certification entries | COMPLETE | Five authentic supplied involvement entries; no invented certification. |
| 9 | Authentic testimonial or documented outreach | NEEDS USER INPUT | Marty and Nicole have been contacted; responses are pending. Full outreach details and a redacted screenshot are still needed to document the request for the assignment. |
| 10 | Balanced hard/soft skills | COMPLETE | Separate hard-skill groups and soft-skill list. |
| 11 | Explicitly named AI tools | COMPLETE | ChatGPT and Claude. |
| 12 | Made with AI labels on AI-generated images | COMPLETE | No AI-generated images are used. All new diagrams explicitly say illustrative. |
| 13 | Direct resume PDF download | COMPLETE | Final local PDF supplied. Both buttons tested as anonymous browser downloads from the rebuilt dist bundle, without preview or navigation. |
| 14 | Correct resume filename | COMPLETE | Both downloads save as `anar_gantulga_resume.pdf`; downloaded bytes match the supplied source PDF. |
| 15 | Contact information and specific professional ask | COMPLETE | Named career fields, graduation date, recruiter ask, location, email and links. |
| 16 | Three to five personal interests | COMPLETE | Five supplied interests. |
| 17 | Professional photograph in Contact | COMPLETE | Existing portrait included and checked on mobile. |
| 18 | Navigation/social/external links functional | NEEDS VERIFICATION | All local anchors/assets pass; GitHub/portfolio return 200. LinkedIn returns automated-access block 999 and needs manual signed-out verification. Email link syntax checked, delivery not tested. |
| 19 | Public site without authentication | NEEDS VERIFICATION | Existing portfolio URL returns 200. New version is local and not deployed; verify after publishing. |
| 20 | Vertically scrollable website | COMPLETE | Static single-page experience with preserved scrolling behavior. |
| 21 | Readable professional mobile presentation | COMPLETE | Chrome checks at 320, 390, 768, 1024 and 1440 pixels; no horizontal overflow. Mobile screenshot reviewed. |

## D. Remaining assets and evidence

**Required before claiming full compliance:**

- Resume received December 11, 2026: root `anar_gantulga_resume.pdf`. Both download actions are active; no Google Docs URL is needed.
- At least one authentic testimonial with full name, professional title, organization and optional LinkedIn recommendation URL; **or** actual outreach name/title/organization/date/status and a redacted screenshot.
- Final verification of Snow College's 20% average response-time reduction. Update the flagged project and experience text once verified.
- Manual signed-out LinkedIn link check, then signed-out production check after deployment.

**Requested to strengthen the showcase with actual evidence:**

- HopeWork: approved website screenshot, project document or actual timeline.
- Sarah's Cookie Club: approved charter, workbook, presentation or anonymized scope approval.
- UNESCO O-Joven: approved observatory screenshot, framework or non-confidential documentation.
- NoMadX: actual approved prototype/application screenshot.
- Snow IT: anonymized approved workflow record or service dashboard.

Current diagrams are complete illustrative visuals, not empty evidence placeholders. Use approved artifacts when available; verify instructor expectations for illustrative versus documentary visuals.

Only HopeWork's team size (four) is supplied. Provide verified sizes for Sarah's, UNESCO O-Joven, NoMadX and Snow if you want those published. Unknown values are not displayed.

Additional verified outcomes for Sarah's, UNESCO O-Joven or NoMadX are optional improvements; none were fabricated. Revenue, savings, adoption and commercial deployment are not claimed. Confirm the teaching-assistant 30+ / approximately 25% figures against the final resume. No extra credentials are necessary for the current involvement requirement.

## E. Technical validation

- **Production build: PASS.** `python3 tools/build.py`, `python3 tools/check.py`, `python3 tools/publish.py` all succeed. Clean `dist/` is prepared for static Netlify hosting.
- **Linting: no existing linter configured.** JavaScript syntax (`node --check script.js`), Python in-memory compilation, HTML nesting and `git diff --check` pass. These do not replace a full lint tool.
- **Type checking: NOT APPLICABLE.** Existing site uses plain JavaScript/Python; no TypeScript or configured type checker.
- **Responsive testing: PASS.** Headless Chrome at widths 320, 390, 768, 1024 and 1440; no horizontal overflow or escaping elements. Reviewed desktop case study and mobile Contact screenshots. No JavaScript page errors; normal-motion content becomes visible, reduced-motion path works, and mobile menu closes after navigation.
- **Accessibility: PASS for automated WCAG A/AA checks run.** Axe scan found no final violations, including all expanded disclosures and navigation hover/active states. Keyboard Enter toggles case details. Existing focus/skip-link/native details behavior retained. Automated checks do not substitute for a full human assistive-technology audit.
- **Assets and links: PASS locally / partial externally.** Thirty unique IDs, ten ordered sections, nineteen links/anchors checked; all eight image instances decode after expanding the archive. Original unused images remain preserved. GitHub and portfolio HTTP 200; LinkedIn HTTP 999 requires manual verification.
- **Resume: PASS (December 11, 2026).** The finalized 127,216-byte local PDF is included in `dist/`. Both hero and Resume buttons were clicked in a fresh browser context: each downloads `anar_gantulga_resume.pdf`, preserves the page without opening a preview/new tab, and saves bytes matching the source SHA-256. Anonymous HTTP request returns 200 with `application/pdf`. Netlify attachment headers remain configured; production behavior should also be checked after deployment.
- **Netlify compatibility: configured, not deployed.** Static output has no browser authentication or framework/runtime server requirement. No previous Netlify configuration existed in this repository, so existing remote UI overrides must be checked before deployment.

## F. Exact remaining Netlify steps

1. The final resume is supplied and verified. Add real testimonial/outreach information. Verify the flagged Snow metric. Review approved visuals and all content before publishing.
2. If using Google Docs, set `resume.RESUME_GOOGLE_DOCS_URL` in `content/portfolio.json`, enable Anyone with the link / Viewer sharing, run `python3 tools/prepare_resume.py`, and inspect the resulting PDF. Alternatively, place your supplied PDF directly at repository root as `anar_gantulga_resume.pdf`.
3. Run:

   ```sh
   python3 tools/build.py
   python3 tools/check.py
   node --check script.js
   python3 tools/publish.py
   ```

4. Preview locally with `python3 -m http.server 5503 --bind 127.0.0.1`. Review desktop/mobile, disclosures and the actual PDF download.
5. Review and commit the intended changes, then push to the branch already connected to your existing Netlify site. This implementation has not taken those actions.
6. Keep Netlify's base directory at repository root, use its static/no-framework setup and Python 3.9+ build image. The committed `netlify.toml` specifies build command `python3 tools/build.py && python3 tools/check.py && python3 tools/publish.py` and publish directory `dist`. Remove conflicting UI overrides if present.
7. After deployment, visit `https://anargantulga.netlify.app/` while signed out. Verify every section, mobile navigation, LinkedIn/GitHub, archive, metadata, and the actual PDF's content and downloaded filename. Confirm no Netlify site password/authentication is enabled.

Production publication is authorized with the truthful pending-testimonial state. The resume is supplied and verified; authentic recommendations are still pending. Deployment does not imply full university assignment compliance.
