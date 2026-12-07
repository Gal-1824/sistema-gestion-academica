from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('reportes/<str:nombre>/', views.reporte, name='reporte'),
    path('<str:seccion>/', views.lista, name='lista'),
    path('<str:seccion>/nuevo/', views.formulario, name='crear'),
    path('<str:seccion>/<int:pk>/editar/', views.formulario, name='editar'),
]