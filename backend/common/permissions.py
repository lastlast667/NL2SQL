"""
自定义权限类（按需补充）
"""
from rest_framework.permissions import BasePermission


class IsAdminUser(BasePermission):
    """仅管理员可访问"""
    def has_permission(self, request, view):
        return request.user and request.user.is_staff
