# Suggest a resource

Submit an issue with the official URL, purpose, audience and a first learning objective. For the curated library, check the project owner, license, documentation, privacy and maintenance first. No credentials, client reports, offensive automation or executable uploads.

Maintainers can add one pipe-separated line to resources.txt using the existing fields (name, topic, format, level, GitHub owner/repository or HTTPS URL, description, starting point). Use plain text. Run python3 build.py and commit the generated README and dist/catalog.js. To suppress a discovery, add its owner/repository to exclude.txt. Review changes before merging. Only reviewed records appear in the web directory. Refresh the hosted site separately after editing the catalog.
