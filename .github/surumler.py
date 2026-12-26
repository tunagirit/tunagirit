"""Profildeki sürüm numaralarını günceller. Yanıt alınamayan ürünün numarası olduğu gibi kalır."""
import json, os, re, sys, urllib.request

SITE = {'plcloud', 'plcloudsim', 'ladder-master'}  # yayını sitenin kendisi: numara CLAUDE.md'den, diğerlerinde son yayından
VERSION = r'\d+\.\d+\.\d+[a-z]?'
BADGE = re.compile(r'!\[v[\d.]+\]\(https://img\.shields\.io/badge/v[\d.]+-(\w+)\)')


def get(url):
    q = urllib.request.Request(url, headers={'User-Agent': 'profile-versions'})
    if url.startswith('https://api.github.com/') and os.environ.get('GH_TOKEN'):
        q.add_header('Authorization', 'Bearer ' + os.environ['GH_TOKEN'])
    with urllib.request.urlopen(q, timeout=20) as r:
        return r.read().decode()


def version(repo):
    raw = f'https://raw.githubusercontent.com/tunagirit/{repo}/main/'
    if repo in SITE:
        v = re.search(rf'bugünkü numarası: `({VERSION})`', get(raw + 'CLAUDE.md'))[1]
    else:
        tag = json.loads(get(f'https://api.github.com/repos/tunagirit/{repo}/releases/latest'))['tag_name'].lstrip('v')
        # eski düzendeki numaranın yeni karşılığı; 0.x.y zaten yeni düzende
        v = tag if tag.startswith('0.') else dict(re.findall(rf'^\| ({VERSION})[^|]*\| ({VERSION}) \|', get(raw + 'SURUMLER.md'), re.M))[tag]
    if not re.fullmatch(r'0\.\d+\.\d+', v):
        raise ValueError(f'beklenmeyen numara {v}')
    return v


known = {}


def row(line):
    m = re.search(r'\]\(https://github\.com/tunagirit/([\w-]+)\)', line)
    if not m or not BADGE.search(line):
        return line
    repo = m[1]
    if repo not in known:
        try:
            known[repo] = version(repo)
            print(repo, known[repo])
        except Exception as e:
            known[repo] = None
            print(f'::warning::{repo}: numara alınamadı, eskisi kaldı ({type(e).__name__}: {e})')
    v = known[repo]
    return BADGE.sub(lambda b: f'![v{v}](https://img.shields.io/badge/v{v}-{b[1]})', line) if v else line


path = sys.argv[1] if len(sys.argv) > 1 else 'README.md'
old = open(path, encoding='utf-8').read()
new = '\n'.join(map(row, old.split('\n')))
if new != old:
    open(path, 'w', encoding='utf-8').write(new)
