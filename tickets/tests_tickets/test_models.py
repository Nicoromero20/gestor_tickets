from django.test import TestCase
from tickets.models import Usuario, Tarea, Calificacion
from datetime import date

class UsuarioModelTest(TestCase):

    def test_crear_usuario(self):
        user = Usuario.objects.create(nombre="Juan", correo="juan@example.com")
        self.assertEqual(str(user), "Juan")


class TareaModelTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create(nombre="Pedro", correo="pedro@example.com")

    def test_crear_tarea(self):
        tarea = Tarea.objects.create(
            titulo="Test",
            descripcion="Probando modelo",
            fecha_limite=date.today(),
            estado="pendiente",
            asignado_a=self.usuario
        )
        self.assertEqual(str(tarea), "Test (pendiente)")
        self.assertEqual(tarea.asignado_a.nombre, "Pedro")


class CalificacionModelTest(TestCase):

    def test_crear_calificacion(self):
        cal = Calificacion.objects.create(
            nombre="Cliente",
            comentario="Excelente",
            puntaje=9
        )
        self.assertEqual(str(cal), "Cliente (9/10)")
