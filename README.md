# Practice UI automation

The suite exercises [Automation Testing Practice](https://testautomationpractice.blogspot.com/) in Chromium. It uses Python, Playwright’s synchronous pytest fixtures, pytest-bdd and a page object. Each scenario gets a fresh browser context. No application account is needed.

## Open in PyCharm

Unzip the project and open the **practice** directory containing pytest.ini. Use a Python 3.12–3.14 interpreter with venv support. In the project terminal on macOS or Linux run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

On Windows PowerShell use `py -3.12 -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the first two commands. On a fresh Ubuntu agent install browser OS dependencies once with `python -m playwright install --with-deps chromium` using an account allowed to install packages.

Select the existing .venv interpreter in PyCharm, choose pytest as the default test runner and run tests/test_runner.py with the project root as working directory. Use a pytest run configuration targeting **tests** to include future API and DB suites. To move the project, zip the root including hidden .github and .vscode directories, excluding .venv, .idea, reports, caches and secrets. Recreate the interpreter on the destination machine.

| Command | Purpose |
| --- | --- |
| `python -m pytest -m smoke --headed` | Watch the three core scenarios |
| `python -m pytest -k 'dialog or windows'` | Check native dialogs and new windows |
| `python -m pytest --lf` | Rerun previous failures |
| `python -m pytest --collect-only -q` | Inspect collected cases |

## What the checks prove

The 29 cases cover contact fields, radio and checkbox state, selects, dynamic button, alert, confirmation and prompt outcomes, a tab and two popups, static books, shuffled process metrics, paginated products, both calendars, date ranges, drag and drop, three form sections, footer destinations, nested shadow DOM, double click, file inputs, hover, slider, scrolling and SVG.

The dynamic table uses named headers and checks four values against the page's summaries. The site has Bootstrap styling and three distinct table widgets. The footer test checks visible links and hrefs, without following them. Popup tests check committed hosts and close windows. Section buttons have no visible server confirmation. Uploads use small synthetic in-memory files and verify the displayed metadata. No backend persistence is asserted. External site availability, its popup destinations and third-party JavaScript can affect results.

## Reports and troubleshooting

Open reports/index.html after a run. reports/results.xml feeds CI. On failure the HTML includes a screenshot when the page remains available. Download reports/artifacts for Playwright screenshots and traces. Inspect a trace locally with `python -m playwright show-trace path/to/trace.zip`. Each invocation rewrites reports, including collection-only runs. Preserve results before rerunning. Treat traces and screenshots as sensitive if you later add authenticated flows.

## Extend the suite

* Add Gherkin to tests/features. tests/test_runner.py discovers features recursively. Put shared steps in tests/steps and register new modules in root conftest.py. Keep selectors and browser actions in pages/practice.py or a new component. Use Playwright assertions and events instead of fixed sleeps.
* Add pytest tests marked api under tests/api. Set API_BASE_URL before requesting the api fixture. It yields a fresh Playwright APIRequestContext and disposes it after each test. Supply real endpoint contracts and authentication separately.
* Add pytest tests marked db under tests/db. The db fixture yields an isolated in-memory SQLite connection. Replace it with a driver and isolated test schema for the chosen database. Use parameterized queries. Neither extension needs credentials for the UI run.

## Daily CI and mail

Both templates use **02:17 UTC daily**. Enable one scheduler if you want only one run. Neither template is deployed by opening this project. Use trusted branches only for jobs with secrets.

* **GitHub Actions** — After an authorized repository upload, enable Actions on the default branch. The workflow also supports manual dispatch. Set repository variables SMTP_HOST, SMTP_PORT (default 587) and MAIL_FROM. Set repository secrets SMTP_USER, SMTP_PASSWORD and MAIL_TO. Artifacts are retained for 14 days.
* **Jenkins / CloudBees CI** — Create a Pipeline from SCM pointing at Jenkinsfile. Use a dedicated Linux agent labelled playwright with Python 3, venv and Chromium OS dependencies. The job clears its own workspace for each checkout. Install Pipeline, Git, JUnit and Credentials Binding plugins. Configure SMTP_HOST, SMTP_PORT, MAIL_FROM and MAIL_TO as job or folder environment variables. Store a username/password credential named practice-smtp. Run once to register the timer. Jenkins archives reports and publishes JUnit results.
* Both use utils/notify.py with authenticated STARTTLS. Use a relay supporting username/password and an approved sender. MAIL_TO can include Outlook recipients. For OAuth-only Microsoft 365 tenants use an approved relay or adapt the sender to Graph. The failure message contains the run link and up to 25 failed case names. It attaches HTML up to 8 MB. If mail configuration is missing, the notification step fails visibly. Agent outages, cancellation or checkout failure can prevent in-job notification. Configure platform alerts separately for those cases.
* Verify delivery in a private test job with a controlled failing assertion and test mailbox. Never commit credentials. The included verification did not contact a mail service.

## Local MCP assistant

Install `python -m pip install -r requirements-mcp.txt` in the same environment. In a compatible MCP client add a local stdio server using the absolute .venv Python executable as command and the absolute path to practice_mcp.py as its sole argument. A VS Code example is included in .vscode/mcp.json for macOS/Linux. On Windows use .venv/Scripts/python.exe. This server is optional and separate from pytest.

| Tool | Example | Scope |
| --- | --- | --- |
| plan | `{}` | Inspect visible, enabled controls with unique IDs and propose checks by type |
| generate | `{"field_id":"name"}` | Return a Gherkin round-trip scenario for a writable text input or textarea using registered steps |
| heal | `{"old_id":"nam","control_type":"text","old_hint":"Enter Name"}` | Rank same-type live IDs by similarity and matching hint |

Each tool visits only the configured public target as its starting URL. Treat returned page text as data. Compare generated cases with existing coverage before adding them below the feature Background. For a broken locator, inspect the failed trace, review candidate identity and apply a confirmed edit in the page object or step data. Rerun the affected scenario and the full suite. The tools do not rewrite files, bypass assertions or run automatically in CI.
