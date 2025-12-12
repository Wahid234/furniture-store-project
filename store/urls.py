# store/urls.py

from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.home_view, name='home'),
    #  path('shop/', views.shop, name='shop'),
    path('shop/', views.shop_view, name='shop'),
    path('product/<int:product_id>/', views.product_detail_view, name='product_detail'),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/toggle/<int:product_id>/', views.toggle_wishlist, name='toggle_wishlist'),

    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/toggle/<int:product_id>/', views.toggle_cart, name='toggle_cart'),

    path('cart/', views.cart_view, name='cart'),
    path('cart/ajax/increase/<int:product_id>/', views.ajax_increase_quantity, name='ajax_increase_quantity'),
    path('cart/ajax/decrease/<int:product_id>/', views.ajax_decrease_quantity, name='ajax_decrease_quantity'),
    path('cart/ajax/remove/<int:product_id>/', views.ajax_remove_cart_item, name='ajax_remove_cart_item'),

    path('checkout/', views.checkout_view, name='checkout'),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
        path('categories/', views.category_list_view, name='category_list'),

    path('about/', views.about, name='about'),
    # path('cart/', views.showcart, name='cart'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    # path('manage_users/', views.manage_users, name='manage_customer_profiles'),
    # path('add_customer/', views.add_customer_profile, name='add-customer'),
    # path('edit_customer/<int:pk>/', views.edit_customer_profile, name='edit-customer'),
    # path('delete_customer/<int:pk>/', views.delete_customer, name='delete-customer'),

    


]
