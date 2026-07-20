from django.urls import path
from . import views, serializers

urlpatterns = [
    # TODO: 由你实现
    path('login/access-token/',views.login_view, name='api_login'),
    path('login/logout/', views.logout_view, name='api_logout'),
    path('register/', views.register_view, name='api_register'),
    path('user/info/', views.get_user_view, name='api_get_user'),
    path('user/pwd/', views.update_user_password_view, name='api_update_user_password'),
    path('user/language/', views.update_user_language_view, name='api_update_user_language'),
]
