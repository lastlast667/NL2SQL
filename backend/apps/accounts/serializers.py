from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    """
    用户注册序列化器
    """
    created_at = serializers.DateTimeField(source='date_joined', read_only=True, format='%Y-%m-%dT%H:%M:%S')
    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'email', 'created_at']
        extra_kwargs = {
            'password': {'write_only': True, 'min_length': 6, 'max_length': 32},
            'username': {'min_length': 3, 'max_length': 32},
        }

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class UserInfoSerializer(serializers.ModelSerializer):
    """
    用户信息序列化器
    """
    account = serializers.CharField(source='username')
    name = serializers.CharField(source='first_name')

    class Meta:
        model = User
        fields = ['id', 'account', 'name', 'email', 'language', 'exp', 'time', 'weight', 'origin']

class ChangePasswordSerializer(serializers.Serializer):
    """
    用户更新密码序列化器
    """
    old_password = serializers.CharField(required=True, write_only=True)
    new_password = serializers.CharField(required=True, write_only=True, min_length=6, max_length=32)

    def validate_old_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError('旧密码错误')
        return value

    def validate_new_password(self, value):
        if self.initial_data.get('old_password') == value:
            raise serializers.ValidationError('新密码不能与旧密码相同')
        return value

    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user


class ChangeLanguageSerializer(serializers.Serializer):
    """
    用户修改语言序列化器
    """
    language = serializers.CharField(required=True)

    def save(self, **kwargs):
        user = self.context['request'].user
        user.language = self.validated_data['language']
        user.save()
        return user
