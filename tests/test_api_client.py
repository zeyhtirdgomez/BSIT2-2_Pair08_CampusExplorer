from api_client import fetch_users
from unittest.mock import patch, Mock
import pytest
from requests.exceptions import RequestException, HTTPError

@patch("api_client.requests.get")
def test_fetch_user_http_error(mock_get):
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = HTTPError("500 Server Error")
    mock_get.return_value = mock_response

    with pytest.raises(HTTPError):
        fetch_users()

@patch("api_client.requests.get")
def test_fetch_user_network_error(mock_get):
    mock_response = Mock()
    mock_get.side_effect = RequestException("Connection Failed")

    with pytest.raises(RequestException):
        fetch_users()
