from django.urls import path
from .views import category_list, category_create, category_update, account_list, account_create, account_update


urlpatterns = [
    path('categories', category_list, name='category_list'),
    path('categories/add/', category_create, name='category_create'),
    path('categories/<int:pk>/edit/', category_update, name='category_update'),

    path('wallets/', account_list, name='account_list'),
    path('wallets/add/', account_create, name='account_create'),
    path('wallets/<int:pk>/edit/', account_update, name='account_update'),

]