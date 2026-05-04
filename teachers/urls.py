from django.urls import path
from . import views

urlpatterns = [
    # Teacher URLs
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teachers/add/', views.add_teacher, name='add_teacher'),
    path('teachers/update/<int:id>/', views.update_teacher, name='update_teacher'),
    path('teachers/delete/<int:id>/', views.delete_teacher, name='delete_teacher'),

    # Student URLs
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/update/<int:id>/', views.update_student, name='update_student'),
    path('students/delete/<int:id>/', views.delete_student, name='delete_student'),

    # Principal URL
    path('principal/', views.principal_page, name='principal_page'),
]