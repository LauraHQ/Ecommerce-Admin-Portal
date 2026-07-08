import re
from productos.models import Categoria
from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib import messages
from django.db.models import Q # permite hacer búsquedas más complejas
from django.core.paginator import Paginator # permite paginar los resultados

from .models import Producto
from .forms import ProductoForm
from django.db.models import ProtectedError
from .forms import CategoriaForm


def make_accent_insensitive_regex(term):
    escaped = re.escape(term)
    replacements = {
        'a': '[aá]', 'á': '[aá]',
        'e': '[eé]', 'é': '[eé]',
        'i': '[ií]', 'í': '[ií]',
        'o': '[oó]', 'ó': '[oó]',
        'u': '[uúü]', 'ú': '[uúü]', 'ü': '[uúü]',
        'n': '[nñ]', 'ñ': '[nñ]'
    }
    result = []
    for char in escaped:
        lower_char = char.lower()
        if lower_char in replacements:
            result.append(replacements[lower_char])
        else:
            result.append(char)
    return "".join(result)


# Listar

def lista_productos(request):
    # evita el N+1
    queryset = Producto.objects.select_related('categoria').all().order_by('-id')
    # Filtra por búsqueda (nombre o descripción)
    query = request.GET.get('q', '').strip()
    if query:
        terms = query.split()
        q_objects = Q()
        for term in terms:
            regex_term = make_accent_insensitive_regex(term)
            q_objects &= (Q(nombre__iregex=regex_term) | Q(descripcion__iregex=regex_term))
        queryset = queryset.filter(q_objects)
    # Filtra por Categoría
    categoria_id = request.GET.get('categoria') or request.GET.get('categoria_id')
    if categoria_id:
        queryset = queryset.filter(categoria_id=categoria_id)
    # Permite la paginación de 10 productos por página
    paginator = Paginator(queryset, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    categorias = Categoria.objects.all()
    return render(
        request,
        'productos/listado.html',
        {
            'page_obj': page_obj,
            'categorias': categorias,
            'query': query,
            'categoria_seleccionada': categoria_id
        }
    )


# Listar Categorías
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categorias/listado_de_categorias.html', {'categorias': categorias})


# Crear

def crear_producto(request):

    if request.method == 'POST':

        form = ProductoForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Producto creado correctamente.'
            )

            return redirect('lista_productos')

    else:

        form = ProductoForm()

    return render(
        request,
        'productos/formulario.html',
        {'form': form}
    )


def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría creada correctamente.')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'categorias/formulario_de_categorias.html', {'form': form})

# Editar

def editar_producto(request, id):

    producto = get_object_or_404(
        Producto,
        pk=id
    )

    if request.method == 'POST':

        form = ProductoForm(
            request.POST,
            instance=producto
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Producto actualizado.'
            )

            return redirect(
                'lista_productos'
            )

    else:

        form = ProductoForm(
            instance=producto
        )

    return render(
        request,
        'productos/formulario.html',
        {'form': form}
    )

# Editar Categoría
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría actualizada.')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'categorias/formulario_de_categorias.html', {'form': form})

# Eliminar

def eliminar_producto(request, id):

    producto = get_object_or_404(
        Producto,
        pk=id
    )

    if request.method == 'POST':

        producto.delete()

        messages.success(
            request,
            'Producto eliminado.'
        )

        return redirect(
            'lista_productos'
        )

    return render(
        request,
        'productos/eliminacion.html',
        {'producto': producto}
    )

# Eliminar Categoría 
def eliminar_categoria(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    if request.method == 'POST':
        try:
            categoria.delete()
            messages.success(request, 'Categoría eliminada.')
            return redirect('lista_categorias')
        except ProtectedError:
            messages.error(request, 'No se puede eliminar la categoría porque contiene productos asociados.')
            return redirect('lista_categorias')
    return render(request, 'categorias/eliminacion_de_categorias.html', {'categoria': categoria})
