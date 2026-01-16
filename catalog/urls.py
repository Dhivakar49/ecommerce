from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name="product_list"),
    path('product/<slug:slug>/', views.product_detail, name="product_detail"),
    path('category/<slug:slug>/', views.category_products, name="category_products"),
    path('cart/', views.cart_view, name="cart_view"),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name="add_to_cart"),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name="remove_from_cart"),
    path('update-cart/<int:product_id>/', views.update_cart, name="update_cart"),
    path('checkout/', views.checkout, name="checkout"),
]
