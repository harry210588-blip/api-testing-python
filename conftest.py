import pytest


@pytest.fixture
def sample_user_payload():
    return {"name": "Test User", "job": "Test Engineer"}


@pytest.fixture(params=[
    {"name": "Harish", "job": "QA"},
    {"name": "Girish", "job": "Dev"}
])
def multiple_user_payload(request):
    return request.param
