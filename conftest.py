import pytest
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "slow_mo": 1000,
    }


@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:3000"


@pytest.fixture
def login_page(page, base_url):
    return LoginPage(page, base_url)
