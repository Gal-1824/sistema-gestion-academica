
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    # CRUD de Facultades
    path('facultades/', views.facultades_lista, name='facultades_lista'),
    path('facultades/nuevo/', views.facultades_crear, name='facultades_crear'),
    path('facultades/<int:pk>/editar/', views.facultades_editar, name='facultades_editar'),
    path('facultades/<int:pk>/desactivar/', views.facultades_desactivar, name='facultades_desactivar'),

    # Reportes
    path('reportes/<str:nombre>/', views.reporte, name='reporte'),

    # Rutas genéricas
    path('<str:seccion>/', views.lista, name='lista'),
    path('<str:seccion>/nuevo/', views.formulario, name='crear'),
    path('<str:seccion>/<int:pk>/editar/', views.formulario, name='editar'),
]
