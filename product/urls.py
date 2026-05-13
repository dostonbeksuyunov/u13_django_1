from django.urls import path
from . import views


urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('create/', views.product_create, name='product_create'),
    path('create_save/', views.product_create_save, name='product_create_save'),
    path('<int:pk>/edit/', views.product_update_form, name='product_update_form'),
    # path('<int:pk>/delete/', views.product_delete, name='product_delete'),
]