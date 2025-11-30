from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.template import RequestContext
from .models import Customer, Drink
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import random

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
            errors.append('Username cannot be empty.')
        elif len(username) < 3:
            errors.append('Username must be at least 3 characters.')

        if not password1:
            errors.append('Password cannot be empty.')
        elif len(password1) < 6:
            errors.append('Password must be at least 6 characters.')

        if password1 != password2:
            errors.append('Passwords do not match.')

        # 如果没有错误，尝试创建用户
        if not errors:
            try:
                from django.contrib.auth import get_user_model
                User = get_user_model()

                # 检查用户名是否已存在
                if User.objects.filter(username=username).exists():
                    errors.append('Username already exists.')
                else:
                    user = User.objects.create_user(username=username, password=password1)
                    login(request, user)
                    messages.success(request, f'Registration successful! Welcome {username}！')

            except Exception as e:
                errors.append('Registration failed; please try again.')

        # 显示所有错误
        for error in errors:
            messages.error(request, error)

    return render(request, 'register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, 'The username and password cannot be empty.')
        else:
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back，{username}！')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    messages.success(request, 'Successfully logged out.')
    return redirect('home')

def dashboard(request):
    """仪表板 - 两个Gallery入口"""
    if not request.user.is_authenticated:
        return redirect('home')
    return render(request, 'dashboard.html')

# 顾客图鉴相关
def customers_gallery(request):
    from .models import Customer
    customers = Customer.objects.all()
    unlocked_count = Customer.objects.filter(is_unlocked=True).count()

    context = {
        'customers': customers,
        'unlocked_count': unlocked_count
    }
    return render(request, 'customers_gallery.html', context)

def customer_detail(request, customer_id):
    """顾客资料卡"""
    if not request.user.is_authenticated:
        return redirect('home')

    try:
        customer = Customer.objects.get(id=customer_id)
        context = {
            'customer': customer
        }

        # 如果是AJAX请求，返回部分HTML
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return render(request, 'customer_detail.html', context)
        else:
            return render(request, 'customer_detail.html', context)

    except Customer.DoesNotExist:
        return render(request, 'customer_detail.html', {'error': 'Customer not found'})

# 饮品图鉴相关
def drinks_gallery(request):
    """饮品图鉴页面"""
    if not request.user.is_authenticated:
        return redirect('home')
    return render(request, 'drinks_gallery.html')

def draw_drink(request):
    """抽取饮品页面"""
    if not request.user.is_authenticated:
        return redirect('home')
    return render(request, 'draw_drink.html')

def drink_detail(request, drink_id):
    """饮品资料卡"""
    if not request.user.is_authenticated:
        return redirect('home')
    return render(request, 'drink_detail.html')

@csrf_exempt
def draw_customer_api(request):
    """抽卡API - 根据概率返回真实顾客数据"""
    print("=== 抽卡API被调用 ===")

    if request.method == 'POST':
        try:
            # 解析前端传来的rarity
            if request.body:
                data = json.loads(request.body)
                rarity = data.get('rarity')
                print(f"接收到的稀有度: {rarity}")
            else:
                rarity = None
        except Exception as e:
            print(f"解析请求数据错误: {e}")
            rarity = None

        # 如果没有传递rarity，就随机生成
        if not rarity:
            rand = random.random() * 100
            if rand < 60:
                rarity = 'common'
            elif rand < 85:
                rarity = 'rare'
            elif rand < 97:
                rarity = 'unique'
            else:
                rarity = 'chaotic'
            print(f"随机生成的稀有度: {rarity}")

        try:
            customers = Customer.objects.filter(rarity=rarity)
            print(f"找到 {customers.count()} 个 {rarity} 稀有度顾客")

            if customers.exists():
                customer = random.choice(list(customers))
                print(f"选中顾客: {customer.name}")

                # 🎯 简单直接地构建图片URL
                image_url = f"/static/images/customers/{customer.id:02d}.jpg"
                print(f"图片URL: {image_url}")

                response_data = {
                    'id': customer.id,
                    'name': customer.name,
                    'display_name': customer.name,
                    'type': f"{customer.rarity.capitalize()} Customer",
                    'rarity': customer.rarity.capitalize(),
                    'rarity_class': customer.rarity,
                    'description': customer.description,
                    'image': image_url,  # 🎯 返回图片URL
                    'is_owned': customer.is_unlocked
                }
                print("返回数据成功")
                return JsonResponse(response_data)
            else:
                print(f"错误: 没有找到 {rarity} 稀有度的顾客")
                return JsonResponse({'error': f'No customers found for rarity: {rarity}'}, status=404)

        except Exception as e:
            print(f"数据库查询错误: {e}")
            return JsonResponse({'error': f'Database error: {str(e)}'}, status=500)

    print("错误: 非POST请求")
    return JsonResponse({'error': 'Only POST method allowed'}, status=405)


def get_customer_detail_api(request, customer_id):
    """获取顾客详情API"""
    try:
        customer = Customer.objects.get(id=customer_id)

        # 🎯 简单直接地构建图片URL
        image_url = f"/static/images/customers/{customer.id:02d}.jpg"

        data = {
            'id': customer.id,
            'name': customer.name,
            'type': f"{customer.rarity.capitalize()} Customer",
            'rarity': customer.rarity.capitalize(),
            'rarity_class': customer.rarity,
            'description': customer.description,
            'image': image_url,  # 🎯 返回图片URL
            'is_owned': customer.is_unlocked
        }
        return JsonResponse(data)
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'Customer not found'}, status=404)