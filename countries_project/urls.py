from django.contrib import admin
from django.urls import path, include
from countries import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('countries/', include('countries.urls')),
    path('stats/', views.stats, name='stats'),
]