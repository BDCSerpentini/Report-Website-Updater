Streamlit Reporter - Publication History patch

Copy the two files in this ZIP into their matching paths in your existing Report-Website-Updater repository:
  src/matador_reporting/github_publisher.py
  tests/test_publication_history.py

The patch was developed against the previously provided Matador_Reporter_Automations_Broadcasts_Streamlit.zip source, not a newer Streamlit archive. Inspect differences if your deployed publisher has since changed.
No GitHub credentials, secrets or dashboard reports.json are included.

Every successful changed-report publish appends an event to publication_history in reports.json, in the same commit as the report data. No change/no event; historical updates are not backfilled. At most 200 latest events kept.
The site only confirms successful repository publication; GitHub Pages deployment is a separate step.
