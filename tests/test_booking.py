
import pytest
import requests
from jsonschema import validate

from config.settings import BASE_URL, USERNAME, PASSWORD


BOOKING_SCHEMA = {
    "type": "object",
    "required": [
        "firstname",
        "lastname",
        "totalprice",
        "depositpaid",
        "bookingdates"
    ],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "number"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
            "properties": {
                "checkin": {"type": "string"},
                "checkout": {"type": "string"}
            }
        },
        "additionalneeds": {"type": "string"}
    }
}


# TC01 - Health check
@pytest.mark.smoke
def test_ping_returns_created_when_api_available(api):
    r = api.get(
        f"{BASE_URL}/ping",
        timeout=10
    )

    assert r.status_code == 201
    assert r.text.strip() == "Created"


# TC02 - Authentication thành công
@pytest.mark.smoke
def test_auth_returns_token_when_credentials_valid(token):
    assert isinstance(token, str)
    assert len(token) > 0


# TC03, TC04, TC05 - Authentication thất bại
@pytest.mark.parametrize(
    "username, password",
    [
        ("admin", "wrongpassword"),
        ("", "password123"),
        ("admin", "")
    ],
    ids=[
        "incorrect-password",
        "empty-username",
        "empty-password"
    ]
)
def test_auth_rejects_login_when_credentials_invalid(
    api, username, password
):
    r = api.post(
        f"{BASE_URL}/auth",
        json={
            "username": username,
            "password": password
        },
        timeout=10
    )

    assert r.status_code == 200

    body = r.json()

    assert body["reason"] == "Bad credentials"
    assert "token" not in body


# TC06 - GET danh sách bookings
def test_list_returns_bookings_when_requested(
    booking_client
):
    r = booking_client.list()

    assert r.status_code == 200
    assert isinstance(r.json(), list)


# TC07 - POST tạo booking
def test_create_returns_valid_id_when_payload_valid(
    booking_client, booking_payload
):
    r = booking_client.create(booking_payload)

    assert r.status_code == 200, r.text

    body = r.json()
    booking_id = body["bookingid"]

    try:
        assert isinstance(booking_id, int)
        assert booking_id > 0

        # So dữ liệu API trả về với dữ liệu đã gửi
        assert body["booking"] == booking_payload

    finally:
        cleanup = booking_client.delete(booking_id)
        assert cleanup.status_code == 201


# TC08 - GET booking vừa tạo
@pytest.mark.smoke
def test_get_returns_created_booking_when_id_exists(
    booking_client, booking
):
    booking_id, payload = booking

    r = booking_client.get(booking_id)

    assert r.status_code == 200

    body = r.json()

    assert body["firstname"] == payload["firstname"]
    assert body["lastname"] == payload["lastname"]
    assert body["totalprice"] == payload["totalprice"]

# TC09 - Kiểm tra JSON Schema
def test_get_validates_schema_when_booking_exists(
    booking_client, booking
):
    booking_id, _ = booking

    r = booking_client.get(booking_id)

    assert r.status_code == 200

    validate(
        instance=r.json(),
        schema=BOOKING_SCHEMA
    )



# TC10 - GET booking không tồn tại
def test_get_returns_404_when_booking_missing(
    booking_client
):
    r = booking_client.get(999999999)

    assert r.status_code == 404


# TC11, TC12 - Lọc booking theo firstname và lastname
@pytest.mark.parametrize(
    "field",
    ["firstname", "lastname"]
)
def test_filter_returns_booking_when_name_matches(
    booking_client, booking, field
):
    booking_id, payload = booking

    r = booking_client.list(
        params={field: payload[field]}
    )

    assert r.status_code == 200

    ids = [
        item["bookingid"]
        for item in r.json()
    ]

    assert booking_id in ids


# TC13 - PUT cập nhật booking hợp lệ
def test_put_updates_booking_when_authorized(
    booking_client, booking
):
    booking_id, payload = booking

    updated = {
        **payload,
        "firstname": "MinhUpdated",
        "totalprice": 200
    }

    r = booking_client.update(booking_id, updated)

    assert r.status_code == 200
    assert r.json()["firstname"] == "MinhUpdated"
    assert r.json()["totalprice"] == 200

    # GET lại để xác minh dữ liệu đã được lưu
    check = booking_client.get(booking_id)

    assert check.status_code == 200
    assert check.json()["firstname"] == "MinhUpdated"
    assert check.json()["totalprice"] == 200


# TC14 - PUT không có xác thực
def test_put_rejects_update_without_auth(
    booking_client, booking
):
    booking_id, payload = booking

    updated = {
        **payload,
        "firstname": "Unauthorized"
    }

    # Gửi request riêng, không kèm credentials
    r = requests.put(
        f"{booking_client.base_url}/booking/{booking_id}",
        json=updated,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        timeout=booking_client.timeout
    )

    assert r.status_code in (401, 403)

    # Xác minh dữ liệu không bị sửa
    check = booking_client.get(booking_id)

    assert check.status_code == 200
    assert check.json()["firstname"] == payload["firstname"]


# TC15 - PATCH cập nhật một phần
def test_patch_updates_needs_when_authorized(
    booking_client, booking
):
    booking_id, payload = booking

    r = booking_client.patch(
        booking_id,
        {"additionalneeds": "Late checkout"}
    )

    assert r.status_code == 200

    # GET lại để xác minh dữ liệu
    check = booking_client.get(booking_id)

    assert check.status_code == 200

    body = check.json()

    assert body["additionalneeds"] == "Late checkout"
    assert body["firstname"] == payload["firstname"]
    assert body["totalprice"] == payload["totalprice"]


# TC16 - DELETE và xác minh xóa thành công
@pytest.mark.smoke
def test_delete_removes_booking_when_authorized(
    booking_client, booking
):
    booking_id, _ = booking

    r = booking_client.delete(booking_id)

    assert r.status_code == 201
    assert r.text.strip() == "Created"

    # GET lại để xác minh đã xóa
    check = booking_client.get(booking_id)

    assert check.status_code == 404
