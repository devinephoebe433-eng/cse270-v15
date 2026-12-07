from urllib.error import HTTPError
from urllib.request import urlopen


def _get_status_code(url):
    try:
        with urlopen(url, timeout=5) as response:
            return response.status
    except HTTPError as error:
        error.close()
        return error.code


def test_admin_qwerty_returns_ok():
    url = "http://127.0.0.1:8000/users/?username=admin&password=qwerty"

    assert _get_status_code(url) == 200


def test_admin_password_returns_unauthorized():
    url = "http://127.0.0.1:8000/users/?username=admin&password=admin"

    assert _get_status_code(url) == 401
