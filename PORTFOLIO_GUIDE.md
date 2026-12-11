# Portfolio editing and publishing

This remains a dependency-free static HTML/CSS/JavaScript site. Existing fonts, neutral colors, photographs, mobile navigation, motion preferences, native disclosures, and scrolling behavior are retained. No framework or runtime dependencies were added.

## Editable files

- `content/portfolio.json`: resume configuration, skills, project facts/metrics/visuals, experience, involvement, credentials, testimonials, outreach, interests, contact and professional links.
- `content/index.template.html`: stable page content, hero, About, education, navigation and metadata. Hero/education prose is intentionally kept as HTML rather than adding a framework.
- `content/technical-archive.html`: all seven original projects with their original descriptions, image paths and links. The original project entries had no individual external links; the professional GitHub link remains available.
- `tools/build.py`: renders the above into `index.html`. **Edit the source files, then rebuild; generated HTML edits will be overwritten.**
- `styles.css`, `script.js`: shared original styling/interaction architecture plus additions.
- `netlify.toml`, `tools/publish.py`: explicit static deployment using only root web assets, excluding content data/tooling from the public bundle.

## Commands

```sh
python3 tools/build.py
python3 tools/check.py
node --check script.js
python3 tools/publish.py
python3 -m http.server 5503 --bind 127.0.0.1
```

Open `http://127.0.0.1:5503` for preview. `dist/` is the Netlify publish directory. Python 3.9+ and Node (for the optional JavaScript syntax check) suffice. No package installation is required. There was no pre-existing build, lint, TypeScript, or test configuration. `tools/check.py` checks HTML nesting, anchors, IDs, assets, required structure and Python syntax; it is not a full HTML conformance validator or general linter.

## Resume

Preferred: place the authentic final PDF at repository root as `anar_gantulga_resume.pdf`. Rebuild. Both hero and Resume section then get identical native same-origin `download="anar_gantulga_resume.pdf"` links. Netlify also sends an attachment header with that filename.

Alternatively, set `resume.RESUME_GOOGLE_DOCS_URL` in `content/portfolio.json` to the actual standard sharing URL. Set Google Docs sharing to **Anyone with the link / Viewer**, then run:

```sh
python3 tools/prepare_resume.py
python3 tools/build.py
```

The helper extracts the ID, requests `https://docs.google.com/document/d/DOCUMENT_ID/export?format=pdf` without authentication, rejects HTML/sign-in responses and files over 20 MB, and saves the PDF locally. It leaves an existing local PDF intact. This deliberately avoids the unreliable cross-origin `download` filename behavior of Google Docs. The local asset must be refreshed explicitly after resume revisions. No editor link is shown. An absent PDF renders a readable pending state, never a broken download action.

Review the actual PDF before publication; a PDF header check cannot verify its content or every PDF viewer's ability to render it. Confirm downloaded filename/content in a signed-out browser after deploying.

## Project visuals and verification

All five primary case studies currently contain accessible, clearly labeled illustrative HTML process diagrams, based solely on supplied facts. They are not screenshots, client documents, evidence of implementation, or AI-generated images. They use no AI image assets. No fake screenshot or empty evidence placeholder is published.

To supply approved evidence, set a project's `image` to:

```json
{"src":"assets/hopework-approved.png","alt":"Describe the actual approved interface","caption":"Approved project screenshot · December 2026"}
```

Place the file at that same path. The build validates its existence. Referenced local assets, including nested `assets/` paths, are copied automatically into the clean publish directory. `visualNeeded` records the outstanding request privately in source data. Review permission/redaction before adding any client material.

`teamSize: null` means unknown and is never rendered as an invented number. Only HopeWork's four-person team is supplied. Its 145 hours and Randon Aviation's 200 hours are planned project scope, not actual effort or savings.

Before publication, verify Snow College's 20% response-time improvement. The case and experience currently label it as resume-reported and pending verification. Once confirmed, update its `verification` text (or remove that field) and the corresponding experience bullet in `portfolio.json`. Confirm Snow teaching metrics (30+ students, approximately 25%) match the final resume too.

## Authentic testimonials and outreach

The section is deliberately marked pending until authentic recommendations arrive. `testimonialPendingMessage` holds the supplied status; first names alone do not constitute documented outreach evidence for the assignment. One to three testimonials are supported:

```json
{
  "text":"Exact authentic recommendation supplied with permission.",
  "name":"Full name",
  "title":"Professional title",
  "organization":"Organization",
  "linkedinUrl":"https://www.linkedin.com/..."
}
```

Add to `testimonials`; omit `linkedinUrl` if unavailable. No messages are sent by this site or its tools.

Documented requests can instead be added to `testimonialOutreach`:

```json
{
  "name":"Person actually contacted",
  "title":"Professional title",
  "organization":"Organization",
  "dateContacted":"YYYY-MM-DD",
  "status":"Awaiting response",
  "screenshot":"redacted-request.png"
}
```

Use the actual date/status and an actual redacted screenshot at the stated path. Rebuild. Only supplied entries appear; the pending message disappears when an authentic testimonial or documented request is present. Outreach is evidence of a request, never presented as an endorsement.

Additional `credentials` entries support `type` (certification, award, scholarship or fellowship), `title`, `issuer`, and `date`. The current list is empty; involvement entries do not imply professional certifications.

## Netlify publication

1. Supply the authentic resume and testimonial/outreach evidence. Verify the 20% metric and review all facts. Obtain approved artifacts if required by your instructor; the five diagrams are explicitly illustrative.
2. Run the four build/validation commands above. Preview both narrow/mobile and desktop widths. Confirm the PDF opens and downloads correctly.
3. Review `git diff`, then commit and push the intended files to the branch connected to your existing Netlify site. The production branch is `main` on `AnarTulgaa/Anar-Gantulga`.
4. Netlify uses the root `netlify.toml`: build command `python3 tools/build.py && python3 tools/check.py && python3 tools/publish.py`; publish directory `dist`; no framework preset or authentication is required. Keep Python 3.9+ available in the build image. If Netlify's existing UI has a base-directory override, set it to repository root.
5. In a signed-out/incognito browser, verify `https://anargantulga.netlify.app/`, navigation and all external links, mobile menu, archive and case disclosures, social preview image, and the PDF download filename `anar_gantulga_resume.pdf`.
6. LinkedIn returns an automated-access block (HTTP 999) during testing. Manually verify your profile link while signed out. GitHub and the existing public portfolio returned HTTP 200.

Production publication with an honest pending testimonial state is authorized. Recommendations have been requested from supervisors Marty and Nicole; responses are pending. This is not yet a completed capstone testimonial requirement. The build intentionally allows local preview before all personal evidence is available; it is not a deployment approval gate.
