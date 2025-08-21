from utils.api_helpers import update_user


def test_update_user():
    user_id = 2
    payload = {"name": "Harish Updated", "job": "Lead QA"}
    response = update_user(user_id, payload)
    res_json = response.json()

    assert response.status_code == 200
    assert res_json["name"] == "Harish Updated"


