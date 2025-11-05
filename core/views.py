from django.shortcuts import render
from Negocio import models as n_models
from Usuarios import models as u_models

def home(request):
    productos_top = n_models.Producto.objects.order_by('-precio')[:3]
    return render(request,"core/home.html",
    {
        "actual_endpoint": "inicio",
        "productos": productos_top,
        "comentarios": u_models.Comentario.objects.all(),
    })

def err_404(request, excp):
    return render(request, "core/404.html", status=404)

def faq(request):
    return render(request,"core/faq.html", {"actual_endpoint": "faq"})

def quienes_somos(request):
    return render(request, "core/quienes_somos.html", {"actual_endpoint": "quienes-somos"})
