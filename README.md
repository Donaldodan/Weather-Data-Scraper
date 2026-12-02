# Weather data collection with Python and Selenium

This script collects temperature and weather conditions for Abuja, London, Berlin, Warsaw and Paris. It demonstrates browser automation around a changing web interface. The output is a list of city records printed to the terminal. The Azure/Kubernetes website deployment is a separate project.

## How a run works

The entry point is [accumweather.py](accumweather.py). It authenticates to Multilogin, connects Selenium to a local browser session, opens the weather site, handles the consent prompt if it appears and processes cities in sequence. For each city it waits for the search box, chooses a result and reads two fields. A per-city timeout returns `N/A` for both readings and allows the loop to continue. A normal run closes the browser.

| Input | Current behavior |
| --- | --- |
| City list and weather page | Configured as Python constants. The scraper selects the first matching search result. |
| Browser session | Requires a running compatible Multilogin launcher, a permitted account and network access to the data source. |
| Authentication and connection settings | The source contains placeholder values. It currently has no environment-variable configuration interface. Keep real account and proxy credentials out of tracked files. |
| Output | City, temperature and condition printed to stdout. Records exist in memory during the run. There is no database, scheduled job, HTTP service or deployment manifest. |

## Inspect the project locally

Use Python 3.9+ with a fresh virtual environment. From the repository root:

~~~sh
python -m venv .venv
~~~

Activate with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then install the imports and check syntax:

~~~sh
python -m pip install requests selenium
python -m py_compile accumweather.py
~~~

The script calls `main()` at import time. For a live run in an authorized environment, the launcher must be running and its account and connection settings must be available to a private, untracked working copy. The entry command is `python accumweather.py`. The current version does not read secrets from the shell. A successful live data collection was not independently reproduced for this case study.

## Troubleshooting and improvements

If one city yields `N/A`, inspect whether the expected result and temperature elements still exist on the page. Absolute XPath selectors depend on page layout. An authentication or launcher error is different. Some failure paths still access success-only response fields, which can hide the first error. Record the status and operation when investigating, and keep response bodies out of shared logs.

The principal lesson is that partial data and a failed run need distinct outcomes. The next steps are to inject credentials at runtime, fail early on non-success HTTP responses, place browser cleanup in a finalization block and test extraction against a local fixture. Record per-city outcomes before adding a scheduler or cloud deployment.

Contributions should include a sanitized fixture and the expected record for any parsing change. The repository currently carries no project license.
