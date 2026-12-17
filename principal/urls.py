from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    
    path('', views.dashboard, name='dashboard'),

    path('facultades/', views.facultades_lista, name='facultades_lista'),
    path('facultades/nuevo/', views.facultades_crear, name='facultades_crear'),
    path('facultades/<int:pk>/editar/', views.facultades_editar, name='facultades_editar'),
    path('facultades/<int:pk>/desactivar/', views.facultades_desactivar, name='facultades_desactivar'),

    path('reportes/<str:nombre>/', views.reporte, name='reporte'),

    path('<str:seccion>/', views.lista, name='lista'),
    path('<str:seccion>/nuevo/', views.formulario, name='crear'),
    path('<str:seccion>/<int:pk>/editar/', views.formulario, name='editar'),
    path('<str:seccion>/<int:pk>/baja/', views.baja, name='baja'),
]

