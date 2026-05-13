from django.urls import path
from .views import book_list, book_create, book_detail, book_update

urlpatterns = [
    path('', book_list, name='book_list'),   # 🔥 MUHIM
    path('create/', book_create, name='book_create'),
    path('detail/<int:id>/', book_detail, name='book_detail'),
    path('update/<int:id>/', book_update, name='book_update'),
]