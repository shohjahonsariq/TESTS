from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<int:pk>/', views.tests_by_category, name='tests'),
    path('start/<int:pk>/', views.start_test, name='start_test'),
    path('question/', views.question_view, name='question'),
    path('result/', views.result_view, name='result'),
]

