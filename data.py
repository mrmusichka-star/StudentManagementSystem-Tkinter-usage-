import json
import os

DATA_FILE = "data.json"

DEFAULT_DATA = {
    "user1": {"login": "teacher", "password": "123", "state": "teacher", "score": "0"},
    "user2": {"login": "alice", "password": "123", "state": "student", "score": "85"},
    "user3": {"login": "bob", "password": "123", "state": "student", "score": "92"},
}


def load_data():
    if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
        save_data(DEFAULT_DATA)
        return dict(DEFAULT_DATA)

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            loaded = json.load(file)
            if type(loaded) is dict:
                return loaded
    except (json.JSONDecodeError, OSError):
        pass

    save_data(DEFAULT_DATA)
    return dict(DEFAULT_DATA)


def save_data(data_dict):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data_dict, file, indent=4, ensure_ascii=False)


def add_data(user_id, login, password, state="student", score="0"):
    data_dict = load_data()
    data_dict[user_id] = {
        "login": login,
        "password": password,
        "state": state,
        "score": str(score),
    }
    save_data(data_dict)
    return data_dict
