from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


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


class Customer(models.Model):
    """顾客模型 - 用于顾客图鉴"""
    RARITY_CHOICES = [
        ('common', 'Common'),
        ('rare', 'Rare'),
        ('unique', 'Unique'),
        ('chaotic', 'Chaotic'),
    ]

    # 主键
    id = models.IntegerField(primary_key=True)

    # 基本信息
    name = models.CharField(max_length=100, verbose_name="姓名")
    description = models.TextField(verbose_name="描述")

    # 稀有度系统
    rarity = models.CharField(
        max_length=20,
        choices=RARITY_CHOICES,
        default='common',
        verbose_name="稀有度"
    )

    # 图片
    image = models.ImageField(
        upload_to='customers/',
        blank=True,
        null=True,
        verbose_name="头像"
    )

    # 解锁状态
    is_unlocked = models.BooleanField(default=False, verbose_name="已解锁")

    class Meta:
        verbose_name = "顾客"
        verbose_name_plural = "顾客"

    def __str__(self):
        return f"{self.id}: {self.name} ({self.get_rarity_display()})"


class Drink(models.Model):
    """饮品模型 - 用于饮品图鉴"""

    # 主键
    id = models.IntegerField(primary_key=True)

    # 基本信息
    name = models.CharField(max_length=100, verbose_name="饮品名称")
    description = models.TextField(verbose_name="描述")
    recipe = models.TextField(blank=True, verbose_name="配方")

    # 价格系统（代替稀有度）
    price = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        verbose_name="价格"
    )

    # 图片
    image = models.ImageField(
        upload_to='drinks/',
        blank=True,
        null=True,
        verbose_name="图片"
    )

    # 解锁状态
    is_unlocked = models.BooleanField(default=False, verbose_name="已解锁")

    class Meta:
        verbose_name = "饮品"
        verbose_name_plural = "饮品"

    def __str__(self):
        return f"{self.id}: {self.name} - ${self.price}"