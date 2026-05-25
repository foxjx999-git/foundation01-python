import json
from learning.service import LearningLog, is_valid_log

def save_logs(file_path: str, logs: list[dict]) ->None:
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)

def load_logs(file_path: str) -> list[LearningLog]:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            logs = json.load(f)

        valid_logs = []

        for log in logs:
            if is_valid_log(log):
                valid_logs.append(log)

        return valid_logs
    
    except FileNotFoundError:
        return []
    
    except json.JSONDecodeError:
        return []