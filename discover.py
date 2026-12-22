"""Search GitHub metadata for review. Never fetch candidate source or releases."""
import datetime, json, os, re, time, urllib.request, urllib.parse
from pathlib import Path

queries = {
 'Tools': ['topic:sbom topic:cyclonedx','topic:vulnerability-management remediation'],
 'Scripts and automation': ['sarif markdown language:python','topic:github-actions sbom'],
 'Bookmarklets': ['bookmarklet accessibility'],
 'Browser add-ons': ['topic:browser-extension privacy tracking','topic:firefox-extension privacy'],
 'Burp Suite notes': ['"Burp Suite" notes extension'],
 'Caido notes': ['caido plugin notes'],
 'ZAP reports': ['"OWASP ZAP" report converter'],
 'Learning': ['topic:secure-coding education'],
}
licenses=set('MIT Apache-2.0 BSD-2-Clause BSD-3-Clause ISC MPL-2.0 GPL-2.0 GPL-3.0 LGPL-2.1 LGPL-3.0 AGPL-3.0 Unlicense CC0-1.0 0BSD'.split())
def search(query):
    args=urllib.parse.urlencode(dict(q=query+' in:name,description is:public archived:false fork:false',sort='updated',per_page=50))
    req=urllib.request.Request('https://api.github.com/search/repositories?'+args,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(req,timeout=30) as res:
        data=json.load(res)
    if data.get('incomplete_results'): raise RuntimeError('Incomplete search')
    return data['items']

def record(r,category,day,previous):
    name=r['full_name']
    spdx=(r.get('license') or {}).get('spdx_id')
    if not re.fullmatch(r'[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+',name): return
    if any(r[k] for k in ('private','archived','disabled','fork')) or spdx not in licenses: return
    description=r.get('description','') or ''
    if not description or re.search(r'exploit|payload|phish|keylog|malware|brute.?force|scanner|bypass|reconnaissance|credential theft|fuzzer|backdoor|reverse shell|attack tool',name+' '+description,re.I): return
    return dict(name=name,category=category,license=spdx,stars=int(r['stargazers_count']),pushed=r['pushed_at'][:10],
                first=previous.get('first',day),last=day)

def refresh(old,blocked,day,fetch):
    entries={key:r for key,r in old.items() if r['name'].lower() not in blocked}
    seen=set()
    for category,terms in queries.items():
        for term in terms:
            for row in fetch(term):
                key=str(row['id'])
                if key in seen: continue
                seen.add(key)
                value=record(row,category,day,entries.get(key,{}))
                if value and value['name'].lower() not in blocked:
                    entries[key]=value
                else: entries.pop(key,None)
    return entries

def render(entries):
    lines=['# Daily discoveries','','[HackIndex](README.md) · **Unreviewed candidates** · '+str(len(entries))+' repositories','','Categories reflect search terms. Check relevance, license and permissions independently. Last seen is the last matching search, not a maintenance guarantee. No candidate code is downloaded or executed.','']
    for title in queries:
        group=[r for r in entries.values() if r['category']==title]
        lines.extend(['## '+title,''])
        if not group:
            lines.extend(['No additional matches yet. See the [selected directory](README.md#directory).',''])
            continue
        lines.extend(['| Repository | License | Stars | Last push | First seen | Last seen |','|---|---|---:|---|---|---|'])
        for r in sorted(group,key=lambda r:(r['last'],r['stars']),reverse=True):
            name=r['name']
            lines.append(f"| [{name}](https://github.com/{name}) | {r['license']} | {r['stars']} | {r['pushed']} | {r['first']} | {r['last']} |")
        lines.append('')
    return '\n'.join(lines)

if __name__=='__main__':
    db=Path('candidates.json')
    old=json.loads(db.read_text()) if db.exists() else {}
    blocked={s.split('|')[4].lower() for s in Path('resources.txt').read_text().splitlines() if s.strip()}
    blocked.update(Path('exclude.txt').read_text().lower().split())
    def paced(term):
        time.sleep(7)
        return search(term)
    entries=refresh(old,blocked,datetime.date.today().isoformat(),paced)
    if not entries: raise RuntimeError('No results, keeping previous list')
    db.write_text(json.dumps(entries,indent=2,sort_keys=True)+'\n')
    Path('DISCOVERIES.md').write_text(render(entries))
