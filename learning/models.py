import uuid
from datetime import datetime

class LearningLogItem:
    def __init__(self, topic: str, minutes: int, summary: str):
        if not topic:
            raise ValueError("topic 不能为空")

        if minutes <= 0:
            raise ValueError("minutes 必须大于 0")

        if not summary:
            raise ValueError("summary 不能为空")
        self.id = str(uuid.uuid4())
        self.topic = topic
        self.minutes = minutes
        self.summary = summary
        self.created_at = datetime.now().isoformat(timespec="seconds")

    def to_dict(self) ->dict:
        return{
            "id": self.id,
            "topic": self.topic,
            "minutes": self.minutes,
            "summary": self.summary,
            "created_at": self.created_at,
        }
    
    def __repr__(self) -> str:
        return f"LearningLogItem(topic={self.topic}, minutes={self.minutes})"