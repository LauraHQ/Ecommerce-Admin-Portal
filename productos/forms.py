from django import forms
from .models import Producto, Categoria

class ProductoForm(forms.ModelForm):

    class Meta:
        model = Producto

        fields = [
            "categoria",
            "nombre",
            "descripcion",
            "precio",
            "stock",
            "activo"
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name == 'activo':
                field.widget.attrs.update({'class': 'form-check-input'})
            elif field_name == 'categoria':
                field.widget.attrs.update({'class': 'form-select'})
            else:
                field.widget.attrs.update({'class': 'form-control'})

    def clean_precio(self):
        precio = self.cleaned_data.get("precio")
        if precio is not None and precio <= 0:
            raise forms.ValidationError(
                "El precio debe ser mayor a cero."
            )
        return precio


    def clean_stock(self):

        stock = self.cleaned_data.get("stock")

        if stock < 0:
            raise forms.ValidationError(
                "El stock no puede ser negativo."
            )

        return stock

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({'class': 'form-control'})
