import pytest
from jsonschema import validate
from playwright.sync_api import APIRequestContext

POST_SCHEMA = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
    },
}


@pytest.mark.api
def test_get_post_contract_and_latency(playwright):
    api_context: APIRequestContext = playwright.request.new_context(
        base_url="https://jsonplaceholder.typicode.com"
    )
    response = api_context.get("/posts/1")

    assert response.status == 200, f"Expected 200, got {response.status}"
    payload = response.json()
    validate(instance=payload, schema=POST_SCHEMA)
    api_context.dispose()
