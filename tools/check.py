"""Validate local links, assets, page structure and portfolio evidence conventions."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote,urlparse
import json
ROOT=Path(__file__).resolve().parent.parent
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids=[]; self.links=[]; self.images=[]; self.downloads=[]; self.stack=[]; self.sections=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag=='a':
            self.links.append(a.get('href',''))
            if 'download' in a: self.downloads.append(a)
        if tag=='img':
            assert a.get('alt'), 'Every image needs meaningful alt text'
            self.images.append(a['src'])
        if tag=='section' and a.get('id')!='education': self.sections.append(a.get('id'))
        if tag not in {'meta','link','img','br','hr','input','source','wbr','area','base','embed','param','track','col'}: self.stack.append(tag)
    def handle_endtag(self,tag):
        assert self.stack and self.stack[-1]==tag, f'Invalid nesting: {tag}, stack {self.stack[-4:]}'
        self.stack.pop()
p=Page(); p.feed((ROOT/'index.html').read_text())
assert not p.stack, p.stack
assert len(p.ids)==len(set(p.ids)), 'Duplicate IDs'
assert p.sections==['hero','about','skills','projects','experience','resume','involvement','testimonials','goals','contact'],p.sections
for href in p.links:
    assert href, 'Empty link'
    if href.startswith('#'): assert href[1:] in p.ids, f'Broken anchor {href}'
for src in p.images:
    assert (ROOT/unquote(src.lstrip('/'))).is_file(),f'Missing image {src}'
if (ROOT/'anar_gantulga_resume.pdf').is_file():
    assert len(p.downloads)==2, 'Both hero and Resume section must offer a PDF download'
for a in p.downloads:
    assert a['download']=='anar_gantulga_resume.pdf'
    assert a['href']=='/anar_gantulga_resume.pdf', 'Resume links must use the same local PDF'
    assert 'target' not in a, 'Resume downloads must not open another tab'
    asset=ROOT/a['href'].lstrip('/')
    assert asset.is_file() and asset.read_bytes().startswith(b'%PDF-'), 'Invalid resume PDF'
data=json.loads((ROOT/'content/portfolio.json').read_text())
assert len(data['projects'])==5
assert data['projects'][0]['teamSize']==4
for project in data['projects']:
    for key in ['title','bottomLine','role','approach','outcome','organization','status','skills']:
        assert project[key],f'Missing {key}'
    assert project.get('image') or project['diagram']
assert 'May 2026 – December 2026' in (ROOT/'index.html').read_text()
for path in (ROOT/'tools').glob('*.py'): compile(path.read_text(),str(path),'exec')
print(f'PASS: HTML nesting, 10 ordered sections, {len(p.ids)} unique IDs, {len(p.links)} links/anchors, {len(p.images)} images, 5 complete case-study structures, Python syntax')
print('Resume download: '+('configured' if p.downloads else 'NEEDS USER INPUT — no download link exposed'))
