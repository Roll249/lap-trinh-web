from django.urls import path

from .views import program_detail, program_list

app_name = 'programs'

urlpatterns = [
    path('', program_list, name='program_list'),
    path('<int:pk>/', program_detail, name='program_detail'),
]
