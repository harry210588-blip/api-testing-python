from utils.api_helpers import delete_user


def test_delete_user():
    response = delete_user(2)
    assert response.status_code == 200

