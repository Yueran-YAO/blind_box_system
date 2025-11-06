from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User  # 使用我们自定义的用户模型
        fields = ['username', 'password1', 'password2']