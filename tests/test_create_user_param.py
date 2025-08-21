from utils.api_helpers import create_user

def test_create_user_param(multiple_user_payload):
    response = create_user(multiple_user_payload)
    assert response.status_code == 201 or response.status_code == 200
    res_json = response.json()
    assert "id" in res_json
    # Optional: verify the name if returned
    if "name" in res_json:
        assert res_json["name"] == multiple_user_payload["name"]