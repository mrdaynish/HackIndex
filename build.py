"""Generate the directory and browser data from the same reviewed entries."""
import json
import re
from pathlib import Path

sections = {
    'Tools': ['Tool'],
    'Scripts and automation': ['Script', 'Automation'],
    'Bookmarklets': ['Bookmarklet'],
    'Browser add-ons': ['Browser add-on'],
    'Burp Suite, Caido and ZAP add-ons': ['Burp Suite','Caido','ZAP'],
    'Guides, standards and practice labs': ['Guide','Standard','Lab','Dataset'],
}

def link(value):
    if re.fullmatch(r'[\w.-]+/[\w.-]+',value):
        return 'https://github.com/'+value
    if re.fullmatch(r'https://[\w.-]+/[\w./#-]*',value):
        return value
    raise ValueError(value)

def main():
    rows = [line.split('|') for line in Path('resources.txt').read_text().splitlines() if line.strip()]
    seen=set()
    for name,topic,kind,level,url,desc,start in rows:
        if any(not field.strip() or re.search(r'[<>&"\[\]]',field) for field in (name,topic,kind,level,desc,start)):
            raise ValueError(name)
        if kind not in sum(sections.values(),[]) or level not in ('Beginner','Intermediate','Advanced'):
            raise ValueError(kind)
        key=link(url).lower().rstrip('/')
        if key in seen: raise ValueError('Duplicate '+key)
        seen.add(key)
    md=['# HackIndex','',f'**{len(rows)} selected resources** for assessment reporting, web security education, browser privacy and vulnerability management.','',
        '[Daily discoveries](DISCOVERIES.md) · [Refresh history](https://github.com/mrdaynish/HackIndex/actions/workflows/discover.yml) · [Suggest a resource](https://github.com/mrdaynish/HackIndex/issues/new?template=resource.yml)','',
        'Download the repository and open **dist/index.html** to search, filter and bookmark entries. Select **Details** for a first step.','','## Directory','']
    body=[]
    for heading,kinds in sections.items():
        group=sorted((r for r in rows if r[2] in kinds),key=lambda r:r[0].casefold())
        slug=heading.lower().replace(',','').replace(' ','-')
        md.append(f'- [{heading}](#{slug}) ({len(group)})')
        body.extend(['','## '+heading,'','| Resource | Type | Purpose | Level |','|---|---|---|---|'])
        for name,topic,kind,level,url,desc,_ in group:
            body.append(f'| [{name}]({link(url)}) | {kind} | {desc} | {level} |')
    md+=['- [Contribute](#contribute)','- [Thanks to contributors](#thanks-to-contributors)']+body
    md+=['','## Contribute','','[Submission guidelines](CONTRIBUTING.md) · [Open an issue](https://github.com/mrdaynish/HackIndex/issues/new?template=resource.yml)','','Daily GitHub searches at 03:17 UTC collect public metadata for review. Unreviewed results stay in [Daily discoveries](DISCOVERIES.md). Check code and permissions before use. External projects retain their licenses.','','## Thanks to contributors','','Maintained by [Mr Danish](https://github.com/mrdaynish). Thanks to the [contributors](https://github.com/mrdaynish/HackIndex/graphs/contributors) and upstream maintainers. Directory structure inspired by [WebHackersWeapons](https://github.com/hahwul/WebHackersWeapons).','']
    Path('README.md').write_text('\n'.join(md))
    Path('dist/catalog.js').write_text('const catalog='+json.dumps(rows,indent=1)+';\n')

if __name__=='__main__': main()
