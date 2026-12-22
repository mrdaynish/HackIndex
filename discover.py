"""Refresh the review queue from public repository metadata only."""
import datetime, json, os, re, time, urllib.request, urllib.parse
from pathlib import Path
queries={'Secure development':'topic:secure-coding','Vulnerability management':'topic:vulnerability-management','Security education':'topic:security-awareness','Remediation':'topic:dependency-management topic:security','Reporting':'topic:security-reporting'}
def get(path):
    req=urllib.request.Request('https://api.github.com/'+path,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(req,timeout=25) as res:
        return json.load(res)
def eligible(r,seen):
    return (not any(r[k] for k in ('private','archived','disabled','fork')) and r.get('license') and r.get('description')
        and re.fullmatch(r'[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+',r['full_name']) and r['full_name'].lower() not in seen)
def main():
    seen={s.split('|')[4].lower() for s in Path('resources.txt').read_text().splitlines()}
    seen.update(Path('exclude.txt').read_text().lower().split())
    lines=['# Daily discoveries','','[Selected library](README.md) · Unreviewed GitHub metadata. No downloads or security endorsements.','','Sample of up to five matches per category. Ordered by most recent push within each search. Stars and activity do not establish quality.','']
    today=datetime.date.today()
    for title,query in queries.items():
        time.sleep(7)
        search=query+' is:public fork:false archived:false stars:>=5 pushed:>='+str(today-datetime.timedelta(days=365))
        result=get('search/repositories?'+urllib.parse.urlencode(dict(q=search,sort='updated',per_page=30)))
        if result.get('incomplete_results'): raise RuntimeError('Incomplete response, keeping previous list')
        lines.extend(['## '+title,''])
        count=0
        for r in sorted(result['items'],key=lambda x:x['pushed_at'],reverse=True):
            if not eligible(r,seen): continue
            name=r['full_name']
            lines.append(f"- [{name}](https://github.com/{name}) · {int(r['stargazers_count'])} stars · pushed {r['pushed_at'][:10]} · [Releases](https://github.com/{name}/releases)")
            seen.add(name.lower())
            count+=1
            if count==5: break
        if not count: lines.append('No new matches.')
        lines.append('')
    if not any(line.startswith('- [') for line in lines): raise RuntimeError('Empty search, retaining previous list')
    Path('DISCOVERIES.md').write_text('\n'.join(lines),encoding='utf8')
if __name__=='__main__': main()
