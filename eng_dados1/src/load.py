import json


class Load:
    def __init__(self):
        pass

    def load_json(self, filename, data):
        with open(f"{filename}.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)