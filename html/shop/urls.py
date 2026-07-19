from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='shop_home'),
    path('product/', views.product, name='shop_product'),
    path('product-list/', views.product_list, name='shop_product_list'),
    path('product/<int:product_id>/', views.product_detail, name='shop_product_detail'),
]
