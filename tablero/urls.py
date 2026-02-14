from django.urls import path
from . import views
urlpatterns = [
    path('<str:nombreEmpresa>/', views.viewTablero, name='viewTablero')
    #path('siguiente-empresa/', views.siguiente_empresa, name='siguiente_empresa'),
]