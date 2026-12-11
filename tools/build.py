#!/usr/bin/env python3
"""Render the dependency-free portfolio. Run from any working directory."""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlparse, quote

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / 'content/portfolio.json').read_text())
def e(value): return escape(str(value), quote=True)
def tags(values, cls='project-tags'): return f'<ul class="{cls}">'+''.join(f'<li>{e(v)}</li>' for v in values)+'</ul>'
def heading(number, label, title, copy=''):
    return f'<div class="section-heading"><div><p class="eyebrow">{number} / {e(label)}</p><h2>{title}</h2></div><p class="section-note">{e(copy)}</p></div>'
def section(id, body, light=False):
    return f'<section id="{id}" class="section{ " light-section" if light else ""}" aria-label="{e(id.replace("-", " ").title())}"><div class="shell">{body}</div></section>'
def safe_url(value):
    parsed=urlparse(value)
    if parsed.scheme != 'https' or not parsed.netloc:
        raise ValueError(f'Expected an HTTPS URL: {value}')
    return e(value)
def local_asset(value):
    path=ROOT/value
    if not path.is_file() or not path.resolve().is_relative_to(ROOT):
        raise ValueError(f'Missing local asset: {value}')
    return e(value)

resume=D['resume']
local=resume['localPdf']
# Google Docs may ignore cross-origin download filenames; same-origin PDF is required.
google=resume['RESUME_GOOGLE_DOCS_URL'].strip()
export=''
if google:
    match=re.fullmatch(r'https://docs\.google\.com/document/d/([A-Za-z0-9_-]+)(?:[/?#].*)?',google)
    if not match: raise ValueError('Use a standard Google Docs document sharing URL')
    export=f'https://docs.google.com/document/d/{match[1]}/export?format=pdf'
ready=(ROOT/local).is_file()
if ready and not (ROOT/local).read_bytes().startswith(b'%PDF-'):
    raise ValueError('The local resume must be a valid PDF file')
if ready:
    resume_action=f'<a class="button" href="/{local_asset(local)}" download="anar_gantulga_resume.pdf">Download Resume</a>'
else:
    resume_action='<p class="pending-note">Resume PDF coming soon.</p>'

projects=heading('03','Selected work','Thinking made<br><span class="muted-heading">tangible.</span>','Project delivery, strategic planning, and systems that support better operations.')
for i,p in enumerate(D['projects'],1):
    if p.get('image'):
        visual=f'<figure><img src="{local_asset(p["image"]["src"])}" alt="{e(p["image"]["alt"])}" loading="lazy"><figcaption>{e(p["image"].get("caption",""))}</figcaption></figure>'
    else:
        # Actual facts rendered as a conceptual process, never a fabricated artifact.
        visual='<figure class="case-diagram"><p class="eyebrow">Project framework</p><ol>'+''.join(f'<li><span>{j:02}</span>{e(step)}</li>' for j,step in enumerate(p['diagram'],1))+'</ol><figcaption>Illustrative diagram · based on the project description; not a project artifact.</figcaption></figure>'
    metrics='<div class="case-metrics">'+''.join(f'<div><strong>{e(v)}</strong><span>{e(label)}</span></div>' for v,label in p['metrics'])+'</div>' if p['metrics'] else ''
    details=''.join(f'<dt>{label}</dt><dd>{e(p[key])}</dd>' for label,key in [('My Role','role'),('Approach','approach'),('Outcome','outcome')])
    verification=f'<p class="verification-note">{e(p["verification"])}</p>' if p.get('verification') else ''
    projects+=f'<article class="project-panel case-study {"case-featured" if i==1 else ""} {"project-reverse" if i%2==0 else ""}" aria-labelledby="case-{i}"><div class="project-image">{visual}</div><div class="project-copy"><p class="project-kicker"><span>{i:02}</span>{e(p["category"])}</p><h3 id="case-{i}">{e(p["title"])}</h3><p class="case-source">{e(p["organization"])}<br><span class="case-status">{e(p["status"])}</span></p>{metrics}<p class="row-label">Bottom Line</p><p>{e(p["bottomLine"])}</p><details class="case-details" {"open" if i==1 else ""}><summary>Role, approach &amp; outcome</summary><dl>{details}</dl>{tags(p["skills"])}</details>{verification}</div></article>'
projects+='<details class="technical-archive"><summary><strong>Technical Archive</strong><span>Explore earlier projects +</span></summary><p>A collection of earlier technical projects exploring software development, interface design, and digital problem-solving.</p><div class="archive-content">'+(ROOT/'content/technical-archive.html').read_text()+'</div></details>'

experience='<div class="experience-list">'
for i,org in enumerate(D['experience'],1):
    roles=''
    for j,(title,date,bullets) in enumerate(org['roles']):
        roles+=f'<div class="{"previous-role" if j else "current-role"}"><div class="role-heading"><p class="role-date">{e(date)}</p></div><h{5 if j else 4}>{e(title)}</h{5 if j else 4}><ul class="role-bullets">'+''.join(f'<li>{e(b)}</li>' for b in bullets)+'</ul></div>'
    if org.get('note'): roles+=f'<p class="pending-note">{e(org["note"])}</p>'
    experience+=f'<article class="experience-entry {"experience-featured" if i==1 else ""}"><div class="experience-meta"><span class="experience-number">{i:02}</span><h3>{e(org["organization"])}</h3><p>{e(org["location"])}</p></div><div class="experience-content">{roles}</div></article>'
experience+='</div>'

involvement=heading('06','Certifications & involvement','Beyond the<br><span class="muted-heading">classroom.</span>','Leadership, collaboration, and professional development beyond traditional academic experiences.')
involvement+='<div class="involvement-list">'+''.join(f'<article><span class="card-number">{i:02}</span><h3>{e(org)}</h3><div><h4>{e(role)}</h4><p>{e(focus)}</p></div></article>' for i,(org,role,focus) in enumerate(D['involvement'],1))+'</div>'
for c in D['credentials']:
    involvement+=f'<article class="credential"><p class="row-label">{e(c["type"])}</p><h3>{e(c["title"])}</h3><p>{e(c["issuer"])} · {e(c["date"])}</p></article>'

# Shared component supports one to three authentic recommendations.
def testimonial(t):
    link=f'<a class="text-link" href="{safe_url(t["linkedinUrl"])}" target="_blank" rel="noopener noreferrer">LinkedIn recommendation ↗</a>' if t.get('linkedinUrl') else ''
    return f'<figure class="testimonial"><blockquote>{e(t["text"])}</blockquote><figcaption><strong>{e(t["name"])}</strong><span>{e(t["title"])} · {e(t["organization"])}</span>{link}</figcaption></figure>'
if len(D['testimonials'])>3: raise ValueError('Display up to three testimonials')
testimonials=heading('07','Testimonials','What others say.','Professional perspectives on leadership, collaboration, and the way I approach work.')
testimonials+=''.join(testimonial(t) for t in D['testimonials'])
for t in D['testimonialOutreach']:
    testimonials+=f'<article class="outreach"><h3>Recommendation request · {e(t["name"])}</h3><p>{e(t["title"])} · {e(t["organization"])}</p><p>Contacted: <time datetime="{e(t["dateContacted"])}">{e(t["dateContacted"])}</time> · {e(t["status"])}</p><figure><img src="{local_asset(t["screenshot"])}" alt="Redacted documentation of a recommendation request to {e(t["name"])}" loading="lazy"><figcaption>Documented outreach · personal details redacted.</figcaption></figure></article>'
if not D['testimonials'] and not D['testimonialOutreach']:
    testimonials+=f'<p class="evidence-pending">{e(D.get("testimonialPendingMessage", "Professional recommendations are pending."))}</p>'

goals=heading('08','Future goals','Where I’m headed.')+'<div class="editorial-grid"><p class="lead">Over the next five years, I aim to advance into operations and supply chain leadership, specializing in international business, operational excellence, and technology-driven process improvement.</p><p class="goal-copy">I am building toward this goal through academic development, hands-on project leadership, international collaboration, and the development of solutions that address complex business challenges.</p></div><div class="goals-grid">'
for i,(title,copy) in enumerate([('Operational Excellence','Improving processes, resource utilization, and organizational performance.'),('International Business','Connecting global markets, supply chains, and business opportunities.'),('Technology & Innovation','Applying digital systems and analytical tools to solve practical business problems.')],1):
    goals+=f'<article><p class="eyebrow">{i:02}</p><h3>{e(title)}</h3><p>{e(copy)}</p></article>'
goals+='</div>'
c=D['contact']
contact=f'<section id="contact" class="shell contact-section" aria-labelledby="contact-title"><div class="contact-panel"><div class="contact-top"><p class="eyebrow">09 / Contact &amp; personal interests</p><span class="contact-location">{e(c["location"])}</span></div><div class="contact-editorial"><div><h2 id="contact-title">Let’s make<br>work <em>better.</em></h2><div class="contact-bottom"><p>Open to opportunities in operations management, supply chain management, production planning, project management, and business analysis following my graduation in May 2027. Interested in connecting with organizations and professionals focused on operational excellence and business innovation.</p></div></div><figure class="contact-portrait"><img src="{local_asset(c["photo"])}" alt="Professional portrait of Anar Gantulga" width="983" height="1299" loading="lazy"></figure></div><p class="contact-ask">Recruiters, hiring managers, and industry professionals: let’s connect about your team’s next operational challenge.</p><a class="button" href="mailto:{e(c["email"])}">Let’s Connect ↗</a><div class="contact-links"><a href="mailto:{e(c["email"])}">{e(c["email"])}</a>'+''.join(f'<a href="{safe_url(c[key])}" target="_blank" rel="noopener noreferrer">{label}<span class="sr-only"> (opens in a new tab)</span> ↗</a>' for key,label in [('linkedin','LinkedIn'),('portfolio','Portfolio'),('github','GitHub')])+f'</div><div class="interests"><h3>Beyond business.</h3>{tags(D["interests"],"interest-list")}</div></div></section>'

values={
'PORTFOLIO_URL':safe_url(c['portfolio']), 'PHOTO_URL':safe_url(c['portfolio'].rstrip('/')+'/'+quote(c['photo'])),
'RESUME_HERO':resume_action if ready else '<a class="text-link" href="#resume">Resume details ↓</a>',
'HARD_SKILLS':'<div class="hard-skill-grid">'+''.join(f'<article class="skill-card"><span class="card-number">{i:02}</span><h4>{e(name)}</h4><ul>'+''.join(f'<li>{e(s)}</li>' for s in skills)+'</ul></article>' for i,(name,skills) in enumerate(D['skills'].items(),1))+'</div>',
'SOFT_SKILLS':tags(D['softSkills'],'soft-skill-list'), 'LANGUAGES':tags(D['languages'],'soft-skill-list'),
'PROJECTS':section('projects',projects), 'EXPERIENCE':experience,
'RESUME':section('resume',heading('05','Resume','Experience. In detail.','A closer look at my professional experience, education, technical capabilities, and leadership background.')+'<div class="resume-document"><svg width="48" height="56" viewBox="0 0 48 56" fill="none" stroke="currentColor" aria-hidden="true"><path d="M8 2h22l10 10v42H8zM30 2v12h10M15 26h18M15 33h18M15 40h12"/></svg><div><h3>Anar Gantulga — Professional Resume</h3><p>anar_gantulga_resume.pdf</p></div>'+resume_action+'</div>',True),
'INVOLVEMENT':section('involvement',involvement), 'TESTIMONIALS':section('testimonials',testimonials,True), 'GOALS':section('goals',goals), 'CONTACT':contact}
page=(ROOT/'content/index.template.html').read_text()
for key,value in values.items(): page=page.replace('{{'+key+'}}',value)
if '{{' in page: raise ValueError('Unresolved template token')
(ROOT/'index.html').write_text(page)
# Optional export is documented, never exposed as a falsely reliable download.
print('Built index.html · resume: '+('local PDF ready' if ready else 'awaiting local PDF')+(' · Google Docs export configured' if export else ''))
