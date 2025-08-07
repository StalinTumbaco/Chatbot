from django.contrib import admin
from .models import Comida, ImagenComida, Ingrediente
from django.core.exceptions import ValidationError

class IngredienteInline(admin.TabularInline):
    model = Ingrediente
    extra = 5
    max_num = 5

    def clean(self):
        super().clean()
        count_non_empty = sum(1 for form in self.forms if form.cleaned_data.get('nombre'))
        if count_non_empty < 1:
            raise ValidationError("Debe ingresar al menos un ingrediente.")


@admin.register(Comida)
class ComidaAdmin(admin.ModelAdmin):
    inlines = [IngredienteInline]

admin.site.register(ImagenComida)
admin.site.register(Ingrediente)