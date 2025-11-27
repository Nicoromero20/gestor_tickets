from django import forms
from .models import Tarea
from .models import Calificacion

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'fecha_limite', 'estado', 'asignado_a']
        widgets = {
            'fecha_limite': forms.DateInput(
                attrs={'type': 'date'}  
            )
        }


class CalificacionForm(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ['nombre', 'comentario', 'puntaje']
        widgets = {
            'puntaje': forms.NumberInput(attrs={'min': 1, 'max': 10})
        }       


class CierreTareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['comentario_cierre']
        widgets = {
            'comentario_cierre': forms.Textarea(attrs={'rows': 4}),
        }
        labels = {
            'comentario_cierre': 'Comentario de cierre',
        }
