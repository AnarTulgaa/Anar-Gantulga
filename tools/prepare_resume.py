"""Explicitly fetch the configured public Google Docs PDF to the same-origin asset.
Run only after setting RESUME_GOOGLE_DOCS_URL. Existing local PDFs take priority.
"""
import json,re
from pathlib import Path
from urllib.request import Request,urlopen
ROOT=Path(__file__).resolve().parent.parent
config=json.loads((ROOT/'content/portfolio.json').read_text())['resume']
output=ROOT/config['localPdf']
if output.exists(): raise SystemExit('Local resume already exists; no download needed.')
match=re.fullmatch(r'https://docs\.google\.com/document/d/([A-Za-z0-9_-]+)(?:[/?#].*)?',config['RESUME_GOOGLE_DOCS_URL'].strip())
if not match: raise SystemExit('Set RESUME_GOOGLE_DOCS_URL to a standard public Google Docs sharing URL first.')
url=f'https://docs.google.com/document/d/{match[1]}/export?format=pdf'
with urlopen(Request(url,headers={'User-Agent':'PortfolioResumeExport/1.0'}),timeout=30) as response:
    pdf=response.read(20_000_001)
if len(pdf)>20_000_000 or not pdf.startswith(b'%PDF-'):
    raise SystemExit('Export did not return a PDF under 20 MB. Check public sharing or provide a PDF directly.')
output.write_bytes(pdf)
print(f'Saved {output.name}. Review its contents, then run python3 tools/build.py.')
