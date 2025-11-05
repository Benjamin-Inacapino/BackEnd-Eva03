from django import forms

class FormularioContacto(forms.Form):
    nombre=forms.CharField(label="Nombre",
                         required=True)
    correo=forms.EmailField(label="Correo",
                           required=True)
    mensaje=forms.CharField(label="Mensaje",
                            required=True,
                            widget=forms.Textarea())
