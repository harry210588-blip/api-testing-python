from utils.api_helpers import get_user


def test_get_invalid_user():
    response = get_user(9999)
    assert response.status_code in [400, 400, 401, 404]