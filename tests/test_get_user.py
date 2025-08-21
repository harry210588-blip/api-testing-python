from utils.api_helpers import get_user


def test_get_user():
    response = get_user(2)
    res_json = response.json()

    assert response.status_code == 200
    assert "email" in res_json
    assert res_json["email"], ["id"] == 2

