import requests
from unittest.mock import patch

def get_user(user_id):
    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    return response.json()

@patch("requests.get")
def test_get_user(mock_get):
    mock_get.return_value.status_code == 200
    mock_get.return_value.json.return_value = {'id': 1, 'name': 'Leanne Graham', 'username': 'Bret', 'email': 'Sincere@april.biz',
                                  'address': {'street': 'Kulas Light', 'suite': 'Apt. 556', 'city': 'Gwenborough', 'zipcode': '92998-3874',
                                  'geo': {'lat': '-37.3159', 'lng': '81.1496'}}, 'phone': '1-770-736-8031 x56442', 'website': 'hildegard.org',
                                  'company': {'name': 'Romaguera-Crona', 'catchPhrase': 'Multi-layered client-server neural-net', 'bs': 'harness real-time e-markets'}}
    result = get_user(1)
    assert result["name"]=="Leanne Graham"


