# Django 随笔博客

课程练习 19-1 和 19-5。首页公开展示全部文章，按发布时间从早到晚排列。注册并登录后即可写文章。服务器在处理编辑表单前检查作者身份，其他用户访问编辑地址会得到 404。

## Windows 本地运行

在本目录打开 PowerShell。首次从 GitHub 获取源码后，执行以下命令（开发环境为 Python 3.13）。

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py createsuperuser
.\.venv\Scripts\python manage.py runserver
```

打开 http://127.0.0.1:8000/ 。使用刚创建的超级用户登录 /admin/，在「文章」中添加两篇短文并选择作者，即可重建示例数据。本地已初始化的工作副本只需执行最后一条启动命令，初始管理员凭据见本地的 .local-admin.txt。SQLite 数据库和本地凭据均由 Git 忽略。

## 项目结构

- Blog/ 包含项目设置和 URL 路由。
- blogs/models.py 定义文章、作者及默认排序，migrations/ 保存数据库迁移。
- blogs/forms.py 和 views.py 处理注册、文章展示、发布和编辑。
- blogs/admin.py 配置文章后台。templates/ 包含公共布局、首页和表单页面。
- blogs/tests.py 验证访客阅读、登录要求、作者编辑和跨用户编辑拦截。

## 运行测试

```powershell
.\.venv\Scripts\python manage.py test
```

手动验证时，可注册两个普通账号，用第一个账号发布并修改文章，复制编辑地址后切换到第二个账号访问。页面应返回 404，公开首页仍显示作者保存的内容。
