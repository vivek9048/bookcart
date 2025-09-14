from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_home, name='user_home'),
    path('books/', views.user_books, name='user_books'),
    path('books/<int:book_id>/', views.user_book_detail, name='user_book_detail'),
    path('search/', views.user_search, name='user_search'),
    path("add_to_cart/<int:book_id>", views.add_to_cart, name='add_to_cart'),
    path('view_cart/', views.view_cart, name='view_cart'),
    path('remove_cart/<int:item_id>/', views.remove_from_cart, name='remove_cart'),
    path('increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('create-checkout-session/', views.create_checkout_session, name='create_checkout_session'),
    path('success/', views.success, name='success'),
    path('cancel/', views.cancel, name='cancel'),
]
