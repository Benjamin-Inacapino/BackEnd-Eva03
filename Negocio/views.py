from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from .models import Producto as Productos, Categoria as Categorias

def productos(request):
    cat_todas = Categorias.objects.all()
    cat_seleccion = request.GET.get("categoria")
    pagina = request.GET.get("pagina")
    criterio = request.GET.get("q")

    try:
        if cat_seleccion:
            lista_productos = Productos.objects.filter(categoria=cat_seleccion)
        else:
            lista_productos = Productos.objects.all()

        if criterio:
            lista_productos = lista_productos.filter(
                Q(nombre__icontains=criterio) | Q(descripcion__icontains=criterio)
            )

        lista_productos = lista_productos.order_by("-id")
        paginator = Paginator(lista_productos, 6)
        productos = paginator.page(pagina)

    except PageNotAnInteger:
        productos = paginator.page(1)

    except EmptyPage:
        productos = []

    return render(request,
	"Negocio/productos.html",
	{
		"actual_endpoint": "productos",
                "categorias": cat_todas,
		"productos": productos,
	})

def producto(request, id_producto):
    producto = get_object_or_404(Productos, id=id_producto)

    return render(request, "Negocio/producto.html", {"producto": producto})
