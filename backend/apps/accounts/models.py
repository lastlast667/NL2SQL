from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    用户模型
    """
    language = models.CharField(max_length=10, default='zh-CN')
    exp = models.IntegerField(default=1)       # 经验等级（不用管，默认1）
    time = models.BigIntegerField(default=0)   # 上次登录时间戳（毫秒）
    weight = models.IntegerField(default=0)    # 权重/角色等级（0=普通，>0=管理员）
    origin = models.IntegerField(default=0)    # 用户来源（0=本地创建）

    class Meta:
        db_table = 'user'
        verbose_name = '用户'
        verbose_name_plural = '用户'
        ordering = ['-id']
        unique_together = [['username']]
        indexes = [models.Index(fields=['username'])]
    
    