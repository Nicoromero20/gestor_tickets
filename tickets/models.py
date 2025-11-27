from django.db import models

class Tarea(models.Model):

    ROLES = [
        ('tecnico_nv1', 'Técnico Soporte NV1'),
        ('seguridad_info', 'Ingeniero Seguridad Informática'),
        ('soporte_apps', 'Ingeniero Soporte Aplicaciones'),
        ('desarrollo', 'Ingeniero de Desarrollo'),
        ('servidores', 'Ingeniero Servidores'),
    ]

    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('en progreso', 'En progreso'),
        ('completada', 'Completada'),
        ('cerrado', 'Cerrado'),
    ]

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_limite = models.DateField()

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS
    )

    asignado_a = models.CharField(
        max_length=50,
        choices=ROLES,
        default='tecnico_nv1'
    )

    comentario_cierre = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.titulo} ({self.estado})"


class Calificacion(models.Model):
    tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='calificaciones')

    nombre = models.CharField(max_length=100)
    comentario = models.TextField()
    puntaje = models.IntegerField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} calificó {self.tarea.titulo} con {self.puntaje}/10"
    




