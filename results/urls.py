from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add-student/', views.add_student, name='add_student'),
    path('add-marks/<int:student_id>/', views.add_marks, name='add_marks'),
    path('result/<int:student_id>/', views.view_result, name='view_result'),
    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),
]
