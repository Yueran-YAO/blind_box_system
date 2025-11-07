from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'home.html')


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # 验证逻辑
        errors = []
        if not username:
            errors.append('用户名不能为空')
        elif len(username) < 3:
            errors.append('用户名至少3个字符')

        if not password1:
            errors.append('密码不能为空')
        elif len(password1) < 6:
            errors.append('密码长度至少6位')

        if password1 != password2:
            errors.append('两次输入的密码不一致')

        # 如果没有错误，尝试创建用户
        if not errors:
            try:
                from django.contrib.auth import get_user_model
                User = get_user_model()

                # 检查用户名是否已存在
                if User.objects.filter(username=username).exists():
                    errors.append('用户名已存在')
                else:
                    user = User.objects.create_user(username=username, password=password1)
                    login(request, user)
                    messages.success(request, f'注册成功！欢迎 {username}！')
                    return redirect('home')

            except Exception as e:
                errors.append('注册失败，请重试')

        # 显示所有错误
        for error in errors:
            messages.error(request, error)

    return render(request, 'register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, '用户名和密码不能为空')
        else:
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'欢迎回来，{username}！')
                return redirect('home')
            else:
                messages.error(request, '用户名或密码错误')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    messages.success(request, '已成功退出登录')
    return redirect('home')