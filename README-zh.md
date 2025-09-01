# Task Management System 使用说明（中文）

本项目是一个基于 Django + Docker 的任务管理系统。你可以选择在本地使用虚拟环境启动，也可以使用 Docker 一键启动。

## 📁 项目结构
task-management-system/
├── backend/               # Django 后端代码
│   ├── accounts/
│   ├── apps/
│   ├── docs/
│   ├── logs/
│   ├── media/
│   ├── nginx/
│   ├── static/
│   ├── task_manager/      # Django 主配置目录
│   ├── tasks/
│   ├── teams/
│   ├── templates/
│   ├── tests/
│   ├── db.sqlite3         # 开发数据库
│   ├── docker-compose.yml # 后端专用 compose（可选）
│   ├── Dockerfile         # 后端镜像构建文件
│   ├── manage.py          # Django 管理脚本
│   ├── pytest.ini         # 测试配置
│   └── requirements.txt   # Python 依赖
├── frontend/              # 前端代码目录
├── nginx/                 # 全局 Nginx 配置
├── ssl/                   # SSL 证书
├── tests/                 # 全局测试文件
├── venv/                  # Python 虚拟环境
├── docker-compose.yml     # 全局容器编排（推荐）
└── README.md              # 本文件

## ✅ 环境要求
- Python 3.8+
- Docker & Docker Compose（可选）

## 🚀 本地开发启动
1. 克隆项目
   git clone https://github.com/Magic1gun/task-management-system.git
   cd task-management-system
2. 激活虚拟环境
   Windows:  .\venv\Scripts\activate
   Mac/Linux: source venv/bin/activate
3. 安装依赖
   cd backend
   pip install -r requirements.txt
4. 数据库迁移
   python manage.py migrate
5. 创建超级管理员（可选）
   python manage.py createsuperuser
6. 启动开发服务器
   python manage.py runserver
访问 http://127.0.0.1:8000

## 🐳 Docker 一键启动
1. 在项目根目录执行
   docker-compose up --build
2. 首次运行需初始化数据库
   docker-compose exec backend python manage.py migrate
3. 创建超级管理员（可选）
   docker-compose exec backend python manage.py createsuperuser
4. 访问服务
   后端 API: http://localhost
   管理后台: http://localhost/admin

## 🧪 运行测试
本地: cd backend && pytest
Docker: docker-compose exec backend pytest

## 📌 常见问题
- 端口占用：修改根目录 docker-compose.yml 的端口映射
- 数据库连接失败：确认已执行 migrate
- 静态文件未加载：运行 python manage.py collectstatic
