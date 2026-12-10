#!/usr/bin/env python3
from __future__ import annotations
import argparse, re, sys
from pathlib import Path
from urllib.parse import urlparse

CANON=re.compile(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)',re.I)
TITLE=re.compile(r'<title>\s*(.*?)\s*</title>',re.I|re.S)
BLOCK=re.compile(r'<url>(.*?)</url>',re.S)
LOC=re.compile(r'<loc>([^<]+)</loc>')
ALT=re.compile(r'<xhtml:link[^>]*hreflang="([^"]+)"[^>]*href="([^"]+)"')

def alternate_resolves(root,base,url):
    path=urlparse(url).path; prefix=urlparse(base).path
    if path.startswith(prefix): path=path[len(prefix):]
    if path=='': cands=[root/'index.html']
    elif path.endswith('/'): cands=[root/path/'index.html',root/(path.rstrip('/')+'.html')]
    else: cands=[root/path]
    return any(c.is_file() for c in cands)

def main():
 p=argparse.ArgumentParser(); p.add_argument('--site-dir',default='site'); p.add_argument('--site-url',required=True); a=p.parse_args()
 root=Path(a.site_dir).resolve(); base=a.site_url.rstrip('/')+'/'
 checks=[]
 html=sorted(root.rglob('*.html')) if root.is_dir() else []
 checks.append(('site_exists',root.is_dir()))
 checks.append(('html_exists',bool(html)))
 for f in html:
  text=f.read_text(encoding='utf-8',errors='replace')
  rel=f.relative_to(root).as_posix()
  t=TITLE.search(text); checks.append((f'title:{rel}',bool(t and t.group(1).strip())))
  c=CANON.search(text); cok=bool(c and c.group(1).startswith(base))
  # mkdocs serves 404.html from the theme template as the HTTP 404 page;
  # Material omits the canonical URL there (page.canonical_url is unset),
  # so a missing canonical is expected for that one error document.
  if rel=='404.html' and c is None: cok=True
  checks.append((f'canonical:{rel}',cok))
 sitemap=root/'sitemap.xml'; checks.append(('sitemap_exists',sitemap.is_file()))
 if sitemap.is_file():
  s=sitemap.read_text(encoding='utf-8',errors='replace'); checks.append(('sitemap_uses_site_url',base in s))
  locs=set(); pairs=[]
  for block in BLOCK.findall(s):
   m=LOC.search(block); loc=m.group(1).strip() if m else ''
   if loc: locs.add(loc)
   pairs.append((loc,ALT.findall(block)))
  alts=[u for _,b in pairs for _,u in b]
  checks.append(('sitemap_alternates_absolute',all(u.startswith(base) for u in alts)))
  bad=[u for u in alts if not alternate_resolves(root,base,u)]
  checks.append(('sitemap_alternates_resolve',not bad,','.join(bad[:3])))
  # localized blocks pair their languages; error documents are exempt
  badpair=[loc for loc,b in pairs if b and '/404/' not in loc and {l for l,_ in b}!={'en','vi'}]
  checks.append(('sitemap_alternates_paired',not badpair,','.join(badpair[:3])))
  # every localized page built under vi/ must be reachable from the sitemap
  missing=[]
  for f in sorted(root.glob('vi/**/index.html')):
   if '/search/' in f.as_posix(): continue
   rel=f.relative_to(root).as_posix(); url=base+rel[:-len('index.html')]
   if url not in locs and url not in alts: missing.append(url)
  checks.append(('sitemap_vi_pages_listed',not missing,','.join(missing[:3])))
 robots=root/'robots.txt'
 if robots.exists(): checks.append(('robots_no_block_all','Disallow: /' not in robots.read_text(errors='replace')))
 failed=[c[0] for c in checks if not c[1]]
 for c in checks: print(('PASS' if c[1] else 'FAIL'),c[0]+((' '+c[2]) if len(c)>2 and c[2] else ''))
 print(f'summary: {len(checks)-len(failed)}/{len(checks)} pass')
 return 1 if failed else 0
if __name__=='__main__': raise SystemExit(main())
