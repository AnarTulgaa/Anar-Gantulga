"""Create a clean static bundle without publishing private evidence configuration."""
from html.parser import HTMLParser
from pathlib import Path
from shutil import copy2, rmtree
from urllib.parse import unquote, urlparse
ROOT = Path(__file__).resolve().parent.parent
out=ROOT/'dist'
if out.is_symlink(): raise SystemExit('dist must not be a symlink')
if out.exists(): rmtree(out)  # Only this generated build directory is replaced.
out.mkdir()
paths={p for p in ROOT.iterdir() if p.is_file() and p.suffix.lower() in {'.html','.css','.js','.png','.jpg','.jpeg','.svg','.ico'}}
class Assets(HTMLParser):
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        for key in ('src','href'):
            value=a.get(key,'')
            if not value or value.startswith(('#','data:','mailto:')) or urlparse(value).netloc: continue
            path=(ROOT/unquote(value.lstrip('/'))).resolve()
            if path.is_file() and path.is_relative_to(ROOT): paths.add(path)
Assets().feed((ROOT/'index.html').read_text())
for path in paths:
    target=out/path.relative_to(ROOT)
    target.parent.mkdir(parents=True,exist_ok=True)
    copy2(path,target)
print('Prepared dist/ (clean, including referenced local assets)')
