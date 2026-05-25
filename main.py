from learning.storage import load_logs, save_logs
from learning.service import (
    create_learning_log, 
    add_learning_log, 
    find_log_by_id,
    is_valid_log
    )
from learning.models import LearningLogItem

# file_path = "learning_log.json"

# logs = load_logs(file_path)

# new_log = create_learning_log(
#     topic="模块导入",
#     minutes=30,
#     summary="学习了如何把函数拆分到 service.py 和 storage.py",
# )

# logs = add_learning_log(logs, new_log)

# save_logs(file_path, logs)

# print("当前全部学习记录：")
# for log in logs:
#     print(log)

# found_log = find_log_by_id(logs, new_log["id"])

# print("刚刚新增的记录：")
# print(found_log)

# for log in logs:
#     print(log)
#     print("是否合法：", is_valid_log(log))




# test_item = LearningLogItem(
#     topic="类和对象",
#     minutes=30,
#     summary="学习了如何用类表示一条学习记录",
# )

# print(test_item)
# print(test_item.to_dict())



test_item = LearningLogItem(
    topic="类和对象",
    minutes=30,
    summary="学习了 __repr__ 的作用",
)

print(test_item)
print(test_item.to_dict())