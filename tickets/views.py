from django.views.generic import ListView, DetailView, CreateView, UpdateView, View
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse_lazy
from .models import Tarea, Calificacion
from .forms import TareaForm, CalificacionForm, CierreTareaForm
from .mongo_connection import tareas_collection 

class ListaTareasView(ListView):
    model = Tarea
    template_name = 'tickets/lista_tareas.html'
    context_object_name = 'tareas'
    ordering = ['-fecha_creacion']

class DetalleTareaView(DetailView):
    model = Tarea
    template_name = 'tickets/detalle_tarea.html'
    context_object_name = 'tarea'
    pk_url_kwarg = 'pk' 

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tarea = self.object
        context['calificaciones'] = tarea.calificaciones.all()
        return context

class CrearTareaView(CreateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'tickets/crear_tarea.html'
    success_url = reverse_lazy('lista_tareas')

    def form_valid(self, form):
        # Guardamos la tarea normalmente en la BD relacional
        response = super().form_valid(form)
        tarea = self.object  # la tarea recién guardada

        action = self.request.POST.get("action")

        # Si el usuario presiona el botón Guardar en MongoDB
        if action == "guardar_mongo":
            tarea_mongo = {
                "titulo": tarea.titulo,
                "descripcion": tarea.descripcion,
                "fecha_limite": str(tarea.fecha_limite),
                "estado": tarea.estado,
                "asignado_a": tarea.asignado_a,
                "fecha_creacion": tarea.fecha_creacion.isoformat(),
            }

            tareas_collection.insert_one(tarea_mongo)

        return response

class CalificarTareaView(View):
    def get(self, request, tarea_id):
        tarea = get_object_or_404(Tarea, id=tarea_id)
        form = CalificacionForm()
        return render(request, 'tickets/calificar_tarea.html', {
            'form': form,
            'tarea': tarea
        })

    def post(self, request, tarea_id):
        tarea = get_object_or_404(Tarea, id=tarea_id)
        form = CalificacionForm(request.POST)

        if form.is_valid():
            calificacion = form.save(commit=False)
            calificacion.tarea = tarea  # 🔗 ASIGNACIÓN DE CLAVE FORÁNEA
            calificacion.save()
            return redirect('detalle_tarea', tarea_id)

        return render(request, 'tickets/calificar_tarea.html', {
            'form': form,
            'tarea': tarea
        })

    def form_valid(self, form):
        tarea_id = self.kwargs['tarea_id']
        tarea = Tarea.objects.get(id=tarea_id)
        form.instance.tarea = tarea
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tarea'] = Tarea.objects.get(id=self.kwargs['tarea_id'])
        return context

class ListaCalificacionesView(View):
    def get(self, request):
        calificaciones = Calificacion.objects.select_related('tarea').all()
        return render(request, 'tickets/lista_calificaciones.html', {
            'calificaciones': calificaciones
        })

def cerrar_y_eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == "POST":
        form = CierreTareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()  
            tarea.delete() 
            return redirect('lista_tareas')
    else:
        form = CierreTareaForm(instance=tarea)
    return render(request, 'tickets/cerrar_y_eliminar.html', {'form': form, 'tarea': tarea})   

class EditarTareaView(UpdateView):
    model = Tarea
    fields = ['titulo', 'descripcion', 'estado', 'asignado_a', 'fecha_limite']
    template_name = "tickets/editar_tarea.html"

    def get_success_url(self):
        return reverse_lazy("detalle_tarea", kwargs={"pk": self.object.pk})
    
class AsignacionesView(View):
    def get(self, request):
        roles = dict(Tarea.ROLES)

        asignaciones = []

        for key, nombre in roles.items():
            cantidad = Tarea.objects.filter(asignado_a=key).count()
            asignaciones.append({
                'rol_key': key,
                'rol_nombre': nombre,
                'cantidad': cantidad
            })

        return render(request, 'tickets/asignaciones.html', {
            'asignaciones': asignaciones
        })
    
class AsignacionesDetalleView(View):
    def get(self, request, rol):
        roles = dict(Tarea.ROLES)

        tareas = Tarea.objects.filter(asignado_a=rol)

        return render(request, 'tickets/asignaciones_detalle.html', {
            'rol_nombre': roles.get(rol, rol),
            'tareas': tareas
        })
    



