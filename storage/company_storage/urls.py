from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('usuario/', views.user, name='user'),
    path('archivos/', views.files, name='files'),
    path('actualizar_archivo/<int:pk>', views.updateFile, name='updateFile'),
]