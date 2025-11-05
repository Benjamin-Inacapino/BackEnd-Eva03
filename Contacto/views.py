from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import FormularioContacto

# Create your views here.


def contacto(request):
    form_contacto = FormularioContacto
    if request.method == "POST":
        form_contacto = form_contacto(data=request.POST)

        if form_contacto.is_valid():
            nombre  = request.POST.get("name",    "")
            correo  = request.POST.get("correo",  "")
            mensaje = request.POST.get("mensaje", "")

            return redirect(reverse("contacto")+"?enviado")

    return render(request, "Contacto/contacto.html", {
                    "form": form_contacto,
                    "actual_endpoint": "contacto"
                  })
