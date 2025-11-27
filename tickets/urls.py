from django.urls import path
from tickets import views
from .views import (
    ListaTareasView, DetalleTareaView,
    CrearTareaView, CalificarTareaView,
    ListaCalificacionesView, EditarTareaView, 
    AsignacionesView, AsignacionesDetalleView
)

urlpatterns = [
    path('', ListaTareasView.as_view(), name='lista_tareas'),
    path('tarea/<int:pk>/', DetalleTareaView.as_view(), name='detalle_tarea'),
    path('tarea/crear/', CrearTareaView.as_view(), name='crear_tarea'),
    path('tarea/<int:tarea_id>/calificar/', CalificarTareaView.as_view(), name='calificar_tarea'),
    path('calificaciones/', ListaCalificacionesView.as_view(), name='lista_calificaciones'),
    path('tarea/<int:pk>/cerrar-eliminar/', views.cerrar_y_eliminar_tarea, name='cerrar_y_eliminar_tarea'),
    path('tarea/<int:pk>/editar/', EditarTareaView.as_view(), name='editar_tarea'),
    path('asignaciones/', AsignacionesView.as_view(), name='asignaciones'),
    path('asignaciones/<str:rol>/', AsignacionesDetalleView.as_view(), name='asignaciones_detalle'),
]


