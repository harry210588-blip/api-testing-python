from utils.api_helpers import create_user
from jsonschema import validate
from schemas.user_schema import user_schema


def test_create_user(sample_user_payload):
    response = create_user(sample_user_payload)
    res_json = response.json()

    assert response.status_code == 201
    validate(instance=res_json, schema=user_schema)
    assert res_json["name"] == sample_user_payload["name"]

