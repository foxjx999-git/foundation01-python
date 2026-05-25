from fastapi import APIRouter, HTTPException, status
import logging

from api.schemas import (
    CreateLogRequest, 
    UpdateLogRequest,
    LogResponse, 
    DeleteLogResponse,
    )
from learning.storage import load_logs, save_logs
from learning.service import (
    create_learning_log,
    add_learning_log,
    find_log_by_id,
    delete_log_by_id,
    update_log_by_id
)
from api.config import DATA_FILE_PATH


router = APIRouter(prefix="/api", tags=["learning logs"])

logger = logging.getLogger(__name__)


@router.get("/logs", response_model=list[LogResponse])
def get_logs() -> list[dict]:
    logger.info("开始读取所有学习记录")

    logs = load_logs(DATA_FILE_PATH)

    logger.info("成功读取学习记录，数量：%s", len(logs))

    return logs

@router.post(
        "/logs", 
        response_model=LogResponse,
        status_code=status.HTTP_201_CREATED,
        )
def create_log(request: CreateLogRequest) -> dict:
    try:
        logger.info("开始创建学习记录，topic=%s, minutes=%s", request.topic, request.minutes)

        logs = load_logs(DATA_FILE_PATH)

        new_log = create_learning_log(
            topic=request.topic,
            minutes=request.minutes,
            summary=request.summary,
        )

        logs = add_learning_log(logs,new_log)

        save_logs(DATA_FILE_PATH, logs)

        logger.info("学习记录创建成功，id=%s", new_log["id"])

        return new_log
    
    except ValueError as e:
        logger.warning("创建学习记录失败：%s", str(e))

        raise HTTPException(status_code=400, detail=str(e))
    
@router.get("/logs/{log_id}", response_model=LogResponse)
def get_log_by_id(log_id: str) -> dict:
    logger.info("开始查询学习记录，id=%s", log_id)

    logs = load_logs(DATA_FILE_PATH)

    found_log = find_log_by_id(logs, log_id)

    if found_log is None:
        logger.warning("学习记录不存在，id=%s", log_id)
        raise HTTPException(status_code=404, detail="学习记录不存在")
    
    logger.info("学习记录查询成功，id=%s", log_id)

    return found_log

@router.delete("/logs/{log_id}", response_model=DeleteLogResponse)
def delete_log(log_id: str) -> dict:

    logger.info("开始删除学习记录，id=%s", log_id)

    logs = load_logs(DATA_FILE_PATH)

    found_log = find_log_by_id(logs, log_id)

    if found_log is None:
        logger.warning("删除失败，学习记录不存在，id=%s", log_id)
        raise HTTPException(status_code=404, detail="学习记录不存在")
    
    logs = delete_log_by_id(logs, log_id)

    save_logs(DATA_FILE_PATH, logs)

    logger.info("学习记录删除成功，id=%s", log_id)
    
    return {
        "message": "学习记录已删除",
        "deleted_id": log_id,
    }

@router.put("/logs/{log_id}", response_model=LogResponse)
def update_log(log_id: str, request: UpdateLogRequest) -> dict:
    logger.info("开始修改学习记录，id=%s", log_id)

    logs = load_logs(DATA_FILE_PATH)

    update_log = update_log_by_id(
        logs=logs,
        log_id=log_id,
        topic=request.topic,
        minutes=request.minutes,
        summary=request.summary,
    )

    if update_log is None:
        logger.warning("修改失败，学习记录不存在，id=%s", log_id)
        raise HTTPException(status_code=404, detail="学习记录不存在")
    
    save_logs(DATA_FILE_PATH,logs)

    logger.info ("学习记录修改成功，id=%s", log_id)

    return update_log