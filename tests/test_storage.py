from storage import save_json
import json

records = [
  {
    "id": 2,
    "name": "Ervin Howell",
    "email": "Shanna@melissa.tv",
    "city": "Wisokyburgh",
    "company": "Deckow-Crist"
  },
  {
    "id": 3,
    "name": "Clementine Bauch",
    "email": "Nathan@yesenia.net",
    "city": "McKenziehaven",
    "company": "Romaguera-Jacobson"
  },
  {
    "id": 10,
    "name": "Clementina DuBuque",
    "email": "Rey.Padberg@karina.biz",
    "city": "Lebsackbury",
    "company": "Hoeger LLC"
  }
]

def test_save_json(tmp_path):
    result = save_json(records, tmp_path)

    with open(result, 'r', encoding='utf-8') as file:
        data = json.load(file)
        assert data == records