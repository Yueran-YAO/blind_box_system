from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    # 我们先添加几个简单的字段
    phone = models.CharField(max_length=15, blank=True, null=True, verbose_name='手机号')
    created_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'users'  # 数据库表名
        verbose_name = '用户'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.username