from services import filter_users, normalize_users
from pathlib import Path
import json

file_path = Path(__file__).parent / "fixtures" / "users.json"

with open(file_path, 'r', encoding='utf-8') as file:
    raw_data = json.load(file)

normalized_user = normalize_users(raw_data)

def test_filter_users_case_insensitive():
    '''
    This function tests filter_user() function's case insesitivity
    '''
    result = filter_users(normalized_user, search_text="ervin")
    assert result["count"] == 1
    assert result["users"][0]["name"] == "Ervin Howell" 

def test_no_match_search():
    '''
    This function tests filter_user() function's ability to return 0 result if no record match
    '''    
    result = filter_users(normalized_user, search_text="Inday Sara")
    assert result["count"] == 0
    assert len(result["users"]) == 0

def test_missing_city():
    '''
    This fuction test normalize_user() function's ability to handle a record with a missing city
    '''
    test_data = [{
        "id": 1,
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "Sincere@april.biz",
    }]

    result = normalize_users(test_data)
    assert result[0]["city"] == "Unknown"