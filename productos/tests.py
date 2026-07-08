from django.test import TestCase
from django.urls import reverse
from .models import Categoria, Producto
from .forms import ProductoForm


class CategoriaProductoTests(TestCase):

    def setUp(self):
        # Crear categoría de prueba
        self.categoria = Categoria.objects.create(
            nombre="Tecnología",
            descripcion="Productos de tecnología"
        )
        # Crear producto de prueba
        self.producto = Producto.objects.create(
            categoria=self.categoria,
            nombre="Mouse Inalámbrico",
            descripcion="Mouse óptico de 2.4 GHz",
            precio=15990.00,
            stock=10,
            activo=True
        )

    def test_model_str(self):
        """Verifica el método __str__ de los modelos"""
        self.assertEqual(str(self.categoria), "Tecnología")
        self.assertEqual(str(self.producto), "Mouse Inalámbrico")

    def test_precio_positivo_form(self):
        """Valida que el formulario falle si el precio es menor o igual a cero"""
        form_data = {
            'categoria': self.categoria.id,
            'nombre': 'Teclado Gamer',
            'descripcion': 'Teclado mecánico RGB',
            'precio': 0.00,  # Inválido (debe ser > 0)
            'stock': 5,
            'activo': True
        }
        form = ProductoForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('precio', form.errors)

    def test_stock_negativo_form(self):
        """Valida que el formulario falle si el stock es negativo"""
        form_data = {
            'categoria': self.categoria.id,
            'nombre': 'Teclado Gamer',
            'descripcion': 'Teclado mecánico RGB',
            'precio': 29990.00,
            'stock': -1,  # Inválido (debe ser >= 0)
            'activo': True
        }
        form = ProductoForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('stock', form.errors)

    def test_form_valido(self):
        """Valida que el formulario sea correcto con datos válidos"""
        form_data = {
            'categoria': self.categoria.id,
            'nombre': 'Teclado Gamer',
            'descripcion': 'Teclado mecánico RGB',
            'precio': 29990.00,
            'stock': 5,
            'activo': True
        }
        form = ProductoForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_lista_productos_view(self):
        """Verifica que la vista del listado de productos responda correctamente"""
        response = self.client.get(reverse('lista_productos'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mouse Inalámbrico")

    def test_lista_productos_con_filtro_categoria(self):
        """Verifica que la filtración por categoría en la lista de productos funcione correctamente"""
        categoria_vacia = Categoria.objects.create(nombre="Vaporwave", descripcion="Vaporwave aesthetics")
        producto_otro = Producto.objects.create(
            categoria=categoria_vacia,
            nombre="Teclado Retro",
            precio=45000.00,
            stock=2,
            activo=True
        )
        # Filtrar usando 'categoria' como en el formulario HTML
        response = self.client.get(reverse('lista_productos') + f"?categoria={self.categoria.id}")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mouse Inalámbrico")
        self.assertNotContains(response, "Teclado Retro")

    def test_lista_productos_con_filtro_busqueda_compleja(self):
        """Verifica que se puedan buscar múltiples palabras en cualquier orden"""
        response = self.client.get(reverse('lista_productos') + "?q=Inalámbrico+Mouse")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mouse Inalámbrico")

    def test_lista_productos_con_filtro_busqueda_tildes(self):
        """Verifica que la búsqueda sea insensible a acentos/tildes y eñes"""
        response = self.client.get(reverse('lista_productos') + "?q=inalambrico")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mouse Inalámbrico")

    def test_lista_categorias_view(self):
        """Verifica que la vista de categorías responda y liste las categorías"""
        response = self.client.get(reverse('lista_categorias'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'categorias/listado_de_categorias.html')
        self.assertContains(response, "Tecnología")

    def test_crear_categoria_view(self):
        """Verifica la creación de una nueva categoría"""
        response = self.client.post(reverse('crear_categoria'), {
            'nombre': 'Hogar',
            'descripcion': 'Artículos para el hogar'
        })
        self.assertEqual(response.status_code, 302)  # Redirección tras éxito
        self.assertTrue(Categoria.objects.filter(nombre='Hogar').exists())

    def test_editar_categoria_view(self):
        """Verifica la edición de una categoría existente"""
        response = self.client.post(reverse('editar_categoria', args=[self.categoria.id]), {
            'nombre': 'Tecnología Avanzada',
            'descripcion': 'Productos de tecnología modificada'
        })
        self.assertEqual(response.status_code, 302)
        self.categoria.refresh_from_db()
        self.assertEqual(self.categoria.nombre, 'Tecnología Avanzada')

    def test_eliminar_categoria_con_productos_asociados(self):
        """Verifica que no se pueda eliminar una categoría si tiene productos asociados (ProtectedError)"""
        # Intentar eliminar la categoría que tiene self.producto
        response = self.client.post(reverse('eliminar_categoria', args=[self.categoria.id]))
        self.assertEqual(response.status_code, 302)  # Redirecciona a la lista con un error
        self.assertTrue(Categoria.objects.filter(id=self.categoria.id).exists())  # No debe haberse borrado

    def test_eliminar_categoria_sin_productos(self):
        """Verifica la eliminación de una categoría sin productos"""
        cat_nueva = Categoria.objects.create(nombre="Vacia", descripcion="Sin productos")
        response = self.client.post(reverse('eliminar_categoria', args=[cat_nueva.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Categoria.objects.filter(id=cat_nueva.id).exists())

