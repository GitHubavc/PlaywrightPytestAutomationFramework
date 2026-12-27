import os

import pytest


@pytest.fixture
def api(playwright):
    context = playwright.request.new_context(base_url=os.environ["API_BASE_URL"])
    try:
        yield context
    finally:
        context.dispose()
