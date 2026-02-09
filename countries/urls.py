from django.urls import path
from . import views

app_name = 'countries'

urlpatterns = [
    path('', views.country_list, name='list'),
    path('<str:cca3>/', views.country_detail, name='detail'),
]
