"""
NL2SQL 主路由配置
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # 用户认证（登录/注册/Token）
    path('api/v1/', include('apps.accounts.urls')),

    # 对话管理
    path('api/', include('apps.conversations.urls')),

    # 文件上传与数据管理
    path('api/', include('apps.files.urls')),

    # NL2SQL 查询核心
    path('api/', include('apps.query.urls')),

    # 结果导出
    path('api/', include('apps.export.urls')),

    # 数据源管理
    path('api/', include('apps.datasource.urls')),

    # 仪表盘
    path('api/', include('apps.dashboard.urls')),

    # 系统管理（模型/外观/参数/术语库/Prompt/训练/权限/用户/变量）
    path('api/', include('apps.system.urls')),

    # Admin
    path('admin/', admin.site.urls),
]
