from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import User
from rest_framework_simplejwt.tokens import AccessToken
from .serializers import RegisterSerializer, UserInfoSerializer, ChangePasswordSerializer, ChangeLanguageSerializer



@api_view(["POST"])
@permission_classes([AllowAny])
def login_view(request):
    """
    用户登录接口

    Args:
        request: username=admin&password=123456

    Returns:
        Response: {"access_token": "123456", "token_type": "Bearer"}
    """

    username = request.data.get('username')
    password = request.data.get('password')
    # 1. 参数校验
    if not username or not password:
        return Response({"error": "用户名或密码不能为空"}, status=status.HTTP_400_BAD_REQUEST)
    # 2. 校验用户名是否存在
    user = User.objects.filter(username=username).first()
    if not user:
        return Response({"error": "用户名不存在"}, status=status.HTTP_400_BAD_REQUEST)
    # 3. 校验密码是否正确
    if not user.check_password(password):
        return Response({"error": "密码错误"}, status=status.HTTP_400_BAD_REQUEST)
    access_token = AccessToken.for_user(user)
    return Response({"access_token": str(access_token), "token_type": "Bearer"}, status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([AllowAny])
def register_view(request):
    """
    用户注册接口
    
    Args:
        request: {
            "username": "str(必填，3-32个字符)",
            "password": "str(必填，6-32个字符)",
            "email": "str(可选)"
        }
    
    Returns:
        Response: {
            "id": 1,
            "username": "admin",
            "email": "admin@example.com",
            "created_at": "2023-01-01 00:00:00",
               }
    """
    serializer = RegisterSerializer(data=request.data)
    if not serializer.is_valid():
        errors = serializer.errors
        first_error = next(iter(errors.values()))
        return Response({"error": first_error[0] if isinstance(first_error, list) else first_error},
                        status=status.HTTP_400_BAD_REQUEST)
    # 注册用户
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_OK)
    
@api_view(["POST"])
@permission_classes([AllowAny])
def logout_view(request):
    """
    退出登录接口
    
    Args:
        request: {"access_token": "str"}
        
    Returns:
        Response: {"msg": "logout successful"}
    """
    return Response({"msg": "logout successful"}, status=200)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_user_view(request):
    """
    获取用户信息接口
        
    Returns:
        Response: {
            "id": 1,
            "account": "admin",
            "name": "管理员",
            "email": "admin@example.com",
            "language": "zh-CN",
            "exp":1,
            "time": 1700000000000,
            "weight": 0,
            "origin": 0,
               }
    """
    user = request.user
    
    return Response(UserInfoSerializer(user).data)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def update_user_password_view(request):
    """
    用户更新密码接口
        
    Args:
        request: {
            "old_password": "str(必填)",
            "new_password": "str(必填，6-32个字符)",
        }
        
    Returns:
        Response: {"msg": "password updated successfully"}
    """
    serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
    if not serializer.is_valid():
        errors = serializer.errors
        first_error = next(iter(errors.values()))
        return Response({"error": first_error[0] if isinstance(first_error, list) else first_error},
                        status=status.HTTP_400_BAD_REQUEST)
    # 更新密码
    serializer.save()
    return Response({"msg": "password updated successfully"}, status=status.HTTP_200_OK)

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def update_user_language_view(request):
    """
    用户更新语言接口
        
    Args:
        request: {
            "language": "str(必填)",
        }
        
    Returns:
        Response: {"msg": "successful"}
    """
    serializer = ChangeLanguageSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({"error": "语言不能为空"}, status=status.HTTP_400_BAD_REQUEST)
    # 更新语言
    serializer.save()
    return Response({"msg": "successful"}, status=status.HTTP_200_OK)

    
