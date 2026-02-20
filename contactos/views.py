from django.shortcuts import redirect, render
from .models import Contacto

from .forms import ContactoForm


def lista_contactos(request):
    contactos = Contacto.objects.all()
    return render(request, 'contactos/lista.html', {'contactos': contactos})   

# Create your views here.

def crear_contacto(request):
    form = ContactoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista')
    return render(request, 'contactos/form.html', {'form': form})