import uuid
from datetime import datetime
from typing import TypedDict
from learning.models import LearningLogItem

class LearningLog(TypedDict):
    id: str
    topic: str
    minutes: int
    summary: str
    created_at: str

def create_learning_log(topic: str, minutes: int, summary: str) ->LearningLog:

    log_item = LearningLogItem(
        topic=topic,
        minutes=minutes,
        summary=summary,
    )

    return log_item.to_dict()

def add_learning_log(logs: list[dict], new_log: dict) -> LearningLog:

    logs.append(new_log)

    return logs


    
def find_log_by_id(logs: list[dict], log_id: str) -> LearningLog | None:
    for log in logs:
        if log["id"] == log_id:
            return log
    return None

def delete_log_by_id(logs: list[dict], log_id: str) -> LearningLog:
    new_logs = []

    for log in logs:
        if log["id"] != log_id:
            new_logs.append(log)

    return new_logs

def is_valid_log(log: dict) -> bool:
    required_fields = {
        "id": str,
        "topic": str,
        "minutes": int,
        "summary": str,
        "created_at": str,
    }

    for key, expected_type in required_fields.items():
        if key not in log:
            return False
        
        if not isinstance(log[key], expected_type):
            return False
    
    return True

def update_log_by_id(
        logs: list[LearningLog],
        log_id: str,
        topic: str,
        minutes: int,
        summary: str,
) -> LearningLog | None:
    for log in logs:
        if log["id"] == log_id:
            log["topic"] = topic
            log["minutes"] = minutes
            log["summary"] = summary

            return log
    return None