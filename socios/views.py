from django.shortcuts import render, get_object_or_404
from .models import Organizacion

def index(request):
    organizaciones = Organizacion.objects.all()   
    return render(request, 'socios/index.html', {"organizaciones": organizaciones})

def detalle_nombre(request, org_id):
    organizacion = get_object_or_404(Organizacion, pk=org_id)
    return render(request, 'socios/detalle.html', {"organizacion": organizacion})
# Create your views here.
