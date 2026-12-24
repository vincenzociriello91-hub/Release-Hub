#!/usr/bin/env python3
import argparse,hashlib,json,re,shutil
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote

EXT={'.html','.js','.mjs','.css','.json','.webmanifest','.svg','.png','.jpg','.jpeg','.webp','.gif','.ico','.woff','.woff2','.ttf','.otf','.mp3','.ogg','.wav','.m4a','.mp4','.webm','.md','.txt','.bin'}
TEXT={'.html','.js','.mjs','.css','.json','.webmanifest','.svg','.md','.txt'}
RISK=[rb'github_pat_[A-Za-z0-9_]{40,}',rb'gh[pousr]_[A-Za-z0-9]{30,}',rb'AKIA[0-9A-Z]{16}',rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----\r?\n[A-Za-z0-9+/=\r\n]{80,}-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']
SOURCE={'assistente-banco':'86d76b0abaef20e90bfb4bc7541344e0cc298b4c','tavolo-avventura':'c89043e3f82b0310680f83338e7af84194aec02e'}

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def checked_copy(src,dest,allow_dirs):
    n=0
    for p in sorted(src.rglob('*')):
        if p.is_symlink():raise RuntimeError('Symlink forbidden: '+str(p.relative_to(src)))
        if not p.is_file():continue
        rel=p.relative_to(src)
        if len(rel.parts)>1 and rel.parts[0] not in allow_dirs:continue
        if p.suffix.lower() not in EXT:raise RuntimeError('Unrecognized public web file: '+str(rel))
        if any(x.startswith('.') for x in rel.parts):raise RuntimeError('Hidden file forbidden: '+str(rel))
        if p.suffix.lower() in TEXT and any(re.search(x,p.read_bytes()) for x in RISK):
            raise RuntimeError('Possible credential pattern, no publication: '+str(rel))
        out=dest/rel;out.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,out)
        assert sha(p)==sha(out)
        n+=1
    return n

def patch_worker(p,prefix):
    s=p.read_text();m=re.search(r"const CACHE = '([^']+)';",s)
    if not m:raise RuntimeError('Unknown cache definition: '+p.name)
    version=m.group(1).split('-',1)[1]
    s=s[:m.start()]+f"const CACHE_PREFIX = '{prefix}';\nconst CACHE = CACHE_PREFIX + '{version}';"+s[m.end():]
    if "keys.filter(k => k !== CACHE && k !== 'ta-avvisi')" in s:
        s=s.replace("keys.filter(k => k !== CACHE && k !== 'ta-avvisi')","keys.filter(k => k.startsWith(CACHE_PREFIX) && k !== CACHE)")
    elif "keys.filter(k => k !== CACHE)" in s:
        s=s.replace("keys.filter(k => k !== CACHE)","keys.filter(k => k.startsWith(CACHE_PREFIX) && k !== CACHE)")
    else: raise RuntimeError('Unknown activation cleanup')
    p.write_text(s)

class Links(HTMLParser):
    def __init__(self):super().__init__();self.urls=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag in {'script','img','source','audio','video'} and d.get('src'):self.urls.append(d['src'])
        if tag=='link' and d.get('href'):self.urls.append(d['href'])

def validate_local(root,url):
    u=urlsplit(url)
    if u.scheme or u.netloc or not u.path or u.path.startswith('#'):return
    path=unquote(u.path)
    if path.startswith('/'):raise RuntimeError('Unexpected absolute path: '+url)
    p=(root/path).resolve()
    if not p.is_relative_to(root.resolve()) or not p.exists():raise RuntimeError('Missing web asset: '+str(root)+' '+url)
    
def valid(root):
    parser=Links();parser.feed((root/'index.html').read_text())
    for url in parser.urls:validate_local(root,url)
    manifest=json.loads((root/'manifest.webmanifest').read_text())
    assert manifest.get('start_url')=='./' and manifest.get('scope')=='./'
    for icon in manifest.get('icons',[]):validate_local(root,icon['src'])
    sw=(root/'sw.js').read_text()
    assert 'keys.filter(k => k.startsWith(CACHE_PREFIX) && k !== CACHE)' in sw
    return len(parser.urls)+len(manifest.get('icons',[]))

def main():
    a=argparse.ArgumentParser();a.add_argument('--assistente',type=Path,required=True);a.add_argument('--tavolo',type=Path,required=True);a.add_argument('--out',type=Path,required=True);args=a.parse_args()
    out=args.out
    if out.exists():raise RuntimeError('Output already exists; choose fresh path')
    ab=out/'apps'/'assistente-banco';ta=out/'apps'/'tavolo-avventura'
    n1=checked_copy(args.assistente,ab,set());n2=checked_copy(args.tavolo,ta,{'audio','effetti','icone','lpc','vendor','prova'})
    patch_worker(ab/'sw.js','assistentebanco-hub-');patch_worker(ta/'sw.js','tavoloavventura-hub-public-');patch_worker(ta/'prova'/'sw.js','tavoloavventura-hub-prova-')
    counts=[valid(x) for x in (ab,ta,ta/'prova')]
    (out/'index.html').write_text('<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Web app</title><h1>Web app di Vincenzo</h1><p>Canali distinti di distribuzione.</p><ul><li><a href="apps/assistente-banco/">Assistente Banco</a></li><li><a href="apps/tavolo-avventura/">Tavolo d\'Avventura</a></li><li><a href="apps/tavolo-avventura/prova/">Tavolo d\'Avventura - prova</a></li></ul></html>')
    (out/'.nojekyll').write_text('')
    manifest={'sources':SOURCE,'copied_files':{'assistente-banco':n1,'tavolo-avventura':n2},'local_reference_counts':counts,'changes':['Isolated service worker cache namespaces for three paths; only the same app channel can delete its old hub caches.'],'sha256':{str(p.relative_to(out)):sha(p) for p in sorted(out.rglob('*')) if p.is_file()}}
    (out/'distribution-integrity.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    print(f'Copied {n1+n2} public web files. Three PWA roots checked, {sum(counts)} static references validated.')
if __name__=='__main__':main()
