from django.urls import path
from . import views

urlpatterns = [
    path('', views.teacher_list, name='teacher_list'),
    path('add/', views.add_teacher),
    path('update/<int:id>/', views.update_teacher),
    path('delete/<int:id>/', views.delete_teacher),
]