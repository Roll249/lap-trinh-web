from django.urls import path

from .views import course_detail, course_list, course_pdf, course_print, dashboard

app_name = 'courses'

urlpatterns = [
    path('', course_list, name='course_list'),
    path('dashboard/', dashboard, name='dashboard'),
    path('courses/<int:pk>/', course_detail, name='course_detail'),
    path('courses/<int:pk>/print/', course_print, name='course_print'),
    path('courses/<int:pk>/pdf/', course_pdf, name='course_pdf'),
]
