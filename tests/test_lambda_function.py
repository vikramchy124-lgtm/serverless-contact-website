
import json
import importlib
import pytest


@pytest.fixture
def lambda_module(monkeypatch):
    monkeypatch.setenv("SENDER_EMAIL", "verified@example.com")
    monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
    monkeypatch.setenv("AWS_REGION", "us-east-1")
    monkeypatch.setenv("ALLOWED_ORIGIN", "http://localhost:5500")

    import backend.lambda_function as module
    module = importlib.reload(module)

    class FakeSES:
        def send_email(self, **kwargs):
            return {"MessageId": "test-message-id"}

    monkeypatch.setattr(module, "ses", FakeSES())

    return module


def make_event(data):
    return {"body": json.dumps(data)}


def test_valid_submission(lambda_module):
    event = make_event({
        "name": "John",
        "email": "john@example.com",
        "message": "Hello!"
    })

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 200


def test_missing_fields(lambda_module):
    event = make_event({
        "name": "",
        "email": "john@example.com",
        "message": "Hello!"
    })

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 400


def test_invalid_email(lambda_module):
    event = make_event({
        "name": "John",
        "email": "invalid-email",
        "message": "Hello!"
    })

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 400


def test_invalid_json(lambda_module):
    event = {"body": "{invalid json"}

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 400


def test_ses_failure(lambda_module, monkeypatch):
    class FailedSES:
        def send_email(self, **kwargs):
            raise Exception("SES delivery failed")

    monkeypatch.setattr(lambda_module, "ses", FailedSES())

    event = make_event({
        "name": "John",
        "email": "john@example.com",
        "message": "Testing email failure"
    })

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 500


def test_input_too_long(lambda_module):
    event = make_event({
        "name": "A" * 101,
        "email": "john@example.com",
        "message": "Hello!"
    })

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 400

@pytest.mark.parametrize("field,value", [
    ("name", 123),
    ("email", None),
    ("message", ["Hello"])
])
def test_invalid_field_types(lambda_module, field, value):
    data = {
        "name": "John",
        "email": "john@example.com",
        "message": "Hello!"
    }
    data[field] = value

    result = lambda_module.lambda_handler(make_event(data), None)

    assert result["statusCode"] == 400


def test_non_object_json_body(lambda_module):
    event = {"body": json.dumps(["invalid", "data"])}

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 400


@pytest.mark.parametrize("field,value", [
    ("name", 123),
    ("email", None),
    ("message", ["Hello"])
])
def test_invalid_field_types(lambda_module, field, value):
    data = {
        "name": "John",
        "email": "john@example.com",
        "message": "Hello!"
    }
    data[field] = value

    result = lambda_module.lambda_handler(make_event(data), None)

    assert result["statusCode"] == 400


def test_non_object_json_body(lambda_module):
    event = {"body": json.dumps(["invalid", "data"])}

    result = lambda_module.lambda_handler(event, None)

    assert result["statusCode"] == 400
