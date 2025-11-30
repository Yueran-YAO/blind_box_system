from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # Customers Gallery 流程
    path('dashboard/', views.dashboard, name='dashboard'),
    path('customers/', views.customers_gallery, name='customers_gallery'),
    path('customers/<int:customer_id>/', views.customer_detail, name='customer_detail'),
    path('api/draw/', views.draw_customer_api, name='draw_customer_api'),
    path('api/customer/<int:customer_id>/', views.get_customer_detail_api, name='customer_detail_api'),

    # 预留饮品图鉴路由
    path('drinks/', views.drinks_gallery, name='drinks_gallery'),
    path('drinks/draw/', views.draw_drink, name='draw_drink'),
    path('drinks/<int:drink_id>/', views.drink_detail, name='drink_detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)