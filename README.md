# Python Foundation 01

这是一个用于复习和加固 Python 工程基础的小项目。

项目通过“学习记录管理”这个小功能，练习 Python 在真实项目中的常见用法。

## 已练习内容

- 函数设计
- 类和对象
- 模块导入
- 文件读写
- JSON 处理
- 异常处理
- 类型提示
- 虚拟环境
- 包管理
- `requirements.txt`
- `.gitignore`

## 项目结构

```text
## 项目结构

```text
foundation01-python/
│
├── api/
│   ├── __init__.py
│   ├── config.py              # 配置读取
│   ├── health_router.py       # 健康检查接口
│   ├── logging_config.py      # 日志配置
│   ├── routers.py             # 学习记录 CRUD 接口
│   └── schemas.py             # Pydantic 请求/响应模型
│
├── learning/
│   ├── __init__.py
│   ├── models.py              # 学习记录类
│   ├── service.py             # 业务逻辑
│   └── storage.py             # JSON 文件读写
│
├── api_main.py                # FastAPI 应用入口
├── main.py                    # Python 基础练习入口
├── requirements.txt           # 项目依赖
├── README.md
└── .gitignore
```

## 运行方式

创建虚拟环境：

python -m venv .venv

激活虚拟环境：

```bash
.venv\Scripts\activate
```

安装依赖：

```bash
pip install -r requirements.txt
```

运行项目：

```bash
python main.py
```

## 项目说明

本项目实现了一个简单的学习记录管理功能。

支持：

- 创建学习记录
- 保存到 JSON 文件
- 从 JSON 文件读取
- 根据 id 查找记录
- 根据 id 删除记录
- 校验 JSON 数据是否合法

## 学习目标

通过这个小项目，把 Python 基础语法和工程化写法结合起来，为后续学习 FastAPI、Pydantic、RAG 后端接口打基础。

## FastAPI 接口练习

本项目增加了一个 FastAPI 后端，用于练习接口开发和 CRUD 操作。

### 已实现接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | /health | 健康检查 |
| GET | /api/logs | 查询所有学习记录 |
| POST | /api/logs | 新增学习记录 |
| GET | /api/logs/{log_id} | 查询单条学习记录 |
| PUT | /api/logs/{log_id} | 修改学习记录 |
| DELETE | /api/logs/{log_id} | 删除学习记录 |

### 启动 FastAPI 服务

```bash
uvicorn api_main:app --reload
```

### 打开接口文档

```url
http://127.0.0.1:8000/docs
```

### 环境变量

项目使用 .env 管理配置：

```env
DATA_FILE_PATH=learning_log.json
```