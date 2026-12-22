import json
from pathlib import Path
rows = [line.split('|') for line in Path('resources.txt').read_text().splitlines() if line.strip()]
assert len({r[4].lower() for r in rows}) == len(rows)
links=[]
for name,topic,kind,level,url,desc,start in rows:
    assert not any(c in "".join([name,topic,kind,level,url,desc,start]) for c in "\x3c\x3e\x22")
    assert kind in {"Tool","Lab","Dataset","Guide","Standard"} and level in {"Beginner","Intermediate","Advanced"}
    if not url.startswith('https://'):
        url='https://github.com/'+url
    links.append(f'| [{name}]({url}) | {topic} | {kind} | {level} |')
Path('dist/catalog.js').write_text('const catalog='+json.dumps(rows,indent=1)+';\n')
Path('README.md').write_text('''# HackIndex

A searchable library for pentesting students and assessment teams. Find practice labs, verification standards, reporting tools and vulnerability management resources.

[Daily discoveries](DISCOVERIES.md) · [Automation runs](../../actions/workflows/discover.yml) · [Contribute](CONTRIBUTING.md)

Open **dist/index.html** after downloading the repository. Search with /, filter by subject, format or experience, and save a personal shortlist in this browser. The site works offline except for external links.

## Selected resources

| Resource | Topic | Format | Level |
|---|---|---|---|
'''+'\n'.join(links)+'''

## How discovery works

Every day at 03:17 UTC, GitHub Actions searches for educational and remediation projects. The discovery page lists unreviewed candidates separately. Search is sampled, so a missing result does not mean a project is inactive. The workflow reads public metadata only. It never installs or executes candidate software. A listing is not a security endorsement.

Built by [Mr Danish](https://github.com/mrdaynish). Use training environments only with authorization. External projects retain their own licenses.
''')
