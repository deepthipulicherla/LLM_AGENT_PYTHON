import pytest
import yaml
import json

def pytest_html_report_title(report):
    report.title = "Simple pytest Framework Report"

def pytest_html_results_summary(prefix,summary,postfix):
    prefix.extend([
        "Project : Simple Pytest Framework",
        "Tester : Deepthi"
    ])

def pytest_addoption(parser):
    parser.addoption("--env",action="store",default="dev",help="Environment to run")

@pytest.fixture(scope='session')
def config(request):
    env = request.config.getoption("--env")
    with open(f"config/{env}.yaml") as f:
        data = yaml.safe_load(f)
    data["env"] = env
    return data

@pytest.fixture
def test_data():
    with open("data/testdata.json") as f :
        return json.load(f)
