# Suggest a resource

Submit an issue with the official URL, purpose, audience and a first learning objective. For the curated library, check the project owner, license, documentation, privacy and maintenance first. No credentials, client reports, offensive automation or executable uploads.

Maintainers can add one pipe-separated line to resources.txt using the existing fields (name, topic, format, level, GitHub owner/repository or HTTPS URL, description, starting point). Use plain text. Run python3 build.py and commit the generated README and dist/catalog.js. To suppress a discovery, add its owner/repository to exclude.txt. Review changes before merging. Only reviewed records appear in the web directory. Refresh the hosted site separately after editing the catalog.

## Discovery review

Searches sample up to 50 public repositories per query. They cover software inventories, remediation, report conversion, accessible web review, browser privacy, note-taking and security education. GitHub must recognize a license on the allowlist. Candidates are deduplicated by repository ID and persist between runs. Absence from later search results does not remove an entry. A renamed, archived or deleted project can therefore remain stale. Review the last-seen date and put unwanted owner/repository names in exclude.txt. A rejected name is removed at the next successful refresh. Do not edit generated files by hand.

To propose a new format, update the sections in build.py and add a test. Before submitting a change, run python3 -m unittest and python3 build.py. Use official source links instead of executable links or inline bookmarklet code.
