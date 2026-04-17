from django.urls import path
from .views import (
    login_view,
    dashboard_view,
    product_list_view,
    product_add_view,
    profile_view,
    about_view,
    logout_view,
)

urlpatterns = [
    path('', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('dashboard/', dashboard_view, name='dashboard'),

    path('products/', product_list_view, name='product_list'),
    path('products/add/', product_add_view, name='product_add'),

    path('profile/', profile_view, name='profile'),
    path('about/', about_view, name='about'),
]


