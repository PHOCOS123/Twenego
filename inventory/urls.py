from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('categories/', views.categories, name='categories'),
    path('products/', views.products, name='products'),
    path('sales/', views.sales, name='sales'),
    path('stocks/', views.stocks, name='stocks'),
    path('suppliers/', views.suppliers, name='suppliers'),
    path('users/', views.users, name='users'),
    path('register/', views.display_form, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout')
    
]