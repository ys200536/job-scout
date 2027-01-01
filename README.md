# job-scout

A tiny command-line tool for tracking internship applications. No installs needed — just Python 3.

## Usage

```bash
python scout.py add    # answer the prompts to save a new role
python scout.py list   # show all roles in a table
python scout.py list --status applied   # show only roles with one status
```

The `--status` value must be one of the five statuses below; anything else is rejected with an error.

Each role has a company, title, link, status (`found`, `applied`, `interview`, `offer` or `rejected`) and the date it was added. Roles are saved in `roles.json` next to `scout.py`.
