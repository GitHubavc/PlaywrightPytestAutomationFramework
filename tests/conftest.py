import pytest
import pytest_html



@pytest.fixture
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1440, "height": 950},
            "timezone_id": "UTC", "locale": "en-US"}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    report = (yield).get_result()
    page = item.funcargs.get("page")
    if report.failed and page and not page.is_closed():
        try:
            import base64
            shot = base64.b64encode(page.screenshot(timeout=4000)).decode()
            report.extras = [*getattr(report, "extras", []), pytest_html.extras.png(shot)]
        except Exception as error:
            report.sections.append(("Screenshot unavailable", str(error)))
