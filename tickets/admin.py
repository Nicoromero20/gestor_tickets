from django.contrib import admin
from .models import Tarea, Calificacion

# -------------------------------------------------------
# PERSONALIZACIÓN GENERAL DEL ADMIN
# -------------------------------------------------------

admin.site.site_header = "Gestor de Tickets - Administración"
admin.site.site_title = "Gestor de Tickets"
admin.site.index_title = "Panel de control del sistema"

# -------------------------------------------------------
# INLINES (Calificaciones dentro de Tarea)
# -------------------------------------------------------

class CalificacionInline(admin.TabularInline):
    model = Calificacion
    extra = 1   # Muestra un campo adicional para agregar más calificaciones
    readonly_fields = ('fecha',)  # valores que se calculan automáticamente

# -------------------------------------------------------
# CONFIGURACIÓN DEL ADMIN PARA TAREA
# -------------------------------------------------------

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'get_estado_display_admin', 'get_asignado_display', 'fecha_limite')
    list_filter = ('estado', 'asignado_a')
    search_fields = ('titulo', 'descripcion')
    ordering = ('fecha_limite',)
    inlines = [CalificacionInline]

    fieldsets = (
        ('Información básica', {
            'fields': ('titulo', 'descripcion')
        }),
        ('Asignación y estado', {
            'fields': ('asignado_a', 'estado'),
            'classes': ('collapse',),  # sección colapsable
        }),
        ('Fechas', {
            'fields': ('fecha_limite',)
        }),
    )

    # Métodos para que Django muestre el label y no el valor interno
    def get_asignado_display(self, obj):
        return obj.get_asignado_a_display()
    get_asignado_display.short_description = "Asignado a"

    def get_estado_display_admin(self, obj):
        return obj.get_estado_display()
    get_estado_display_admin.short_description = "Estado"

# -------------------------------------------------------
# CONFIGURACIÓN DEL ADMIN PARA CALIFICACIÓN
# -------------------------------------------------------

@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ('tarea', 'nombre', 'puntaje', 'fecha')
    list_filter = ('puntaje', 'fecha')
    search_fields = ('nombre', 'comentario')
    ordering = ('-fecha',)

    fieldsets = (
        ('Calificación', {
            'fields': ('tarea', 'nombre', 'puntaje')
        }),
        ('Detalles', {
            'fields': ('comentario',),
        }),
        ('Información automática', {
            'fields': ('fecha',),
            'classes': ('collapse',),
        }),
    )

    readonly_fields = ('fecha',)


