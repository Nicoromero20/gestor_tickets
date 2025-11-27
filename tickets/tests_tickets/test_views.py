from django.test import TestCase
from django.urls import reverse
from tickets.models import Tarea, Usuario, Calificacion
from datetime import date

class ViewsTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create(
            nombre="Carlos",
            correo="carlos@example.com"
        )
        self.tarea = Tarea.objects.create(
            titulo="Tarea prueba",
            descripcion="desc",
            fecha_limite=date.today(),
            estado="pendiente",
            asignado_a=self.usuario
        )

    def test_lista_tareas(self):
        response = self.client.get(reverse('lista_tareas'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tickets/lista_tareas.html')

    def test_detalle_tarea(self):
        response = self.client.get(reverse('detalle_tarea', args=[self.tarea.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.tarea.titulo)

    def test_crear_tarea_get(self):
        response = self.client.get(reverse('crear_tarea'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tickets/crear_tarea.html')

    def test_crear_tarea_post(self):
        response = self.client.post(reverse('crear_tarea'), {
            "titulo": "Nueva tarea",
            "descripcion": "test post",
            "fecha_limite": date.today(),
            "estado": "pendiente",
            "asignado_a": self.usuario.id
        })
        self.assertEqual(response.status_code, 302)  # redirección
        self.assertEqual(Tarea.objects.count(), 2)

    def test_calificar_tarea(self):
        response = self.client.post(reverse('calificar_tarea', args=[self.tarea.id]), {
            "nombre": "Cliente",
            "comentario": "Bien",
            "puntaje": 9
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Calificacion.objects.count(), 1)
