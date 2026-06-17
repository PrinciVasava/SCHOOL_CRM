from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add/', views.add_student),
    path('update/<int:id>/', views.update_student),
    path('delete/<int:id>/', views.delete_student),
]