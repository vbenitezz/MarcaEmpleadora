from django.shortcuts import render, get_object_or_404
from .procesarWebScraping import *
import json
from django.http import JsonResponse

def index(request):
    return render(request, 'index.html')
def tables(request):
    return render(request, 'tables.html')
def tables_dynamic(request):
    return render(request, 'tables_dynamic.html')
# def viewTitles(request):
#     field_names = [field.name for field in Empresa._meta.get_fields()]
    
#     return render(request, 'tables_dynamic.html', {'field_names': field_names})
def siguiente_empresa(request, nombre_empresa_actual):
    # Obtener la empresa actual
    empresa_actual = get_object_or_404(Salario, nombre=nombre_empresa_actual)

    # Obtener la siguiente empresa
    siguiente_empresa = Salario.objects.filter(id__gt=empresa_actual.id).first()
    if not siguiente_empresa:
        # Si no hay ninguna empresa posterior, volvemos al principio
        siguiente_empresa = Salario.objects.first()

    return JsonResponse({'nombre': siguiente_empresa.nombre})
# def viewSiguiente(request, nombreEmpresa):
#     empresaActual = get_object_or_404(Salario, nombre=nombreEmpresa)
#     print(empresaActual.id)
#     empresaSiguiente = Salario.objects.filter(id__gt=empresaActual.id).first()
#     if not empresaSiguiente:
#         empresaSiguiente = Salario.objects.first()
#     return JsonResponse({'empresaSiguiente':  empresaSiguiente.nombre})

def viewTablero(request, nombreEmpresa):
    ambienteTrabajo = get_object_or_404(AmbienteTrabajo, nombre=nombreEmpresa)
    salarioPrestaciones = get_object_or_404(SalarioPrestaciones, nombre=nombreEmpresa)
    oportunidadesCarrera = get_object_or_404(OportunidadesCarrera, nombre=nombreEmpresa)
    directorGeneral = get_object_or_404(DirectorGeneral, nombre=nombreEmpresa)
    seguidores = get_object_or_404(Seguidores, nombre=nombreEmpresa)
    webScraping = get_object_or_404(WebScraping, nombre=nombreEmpresa)
    computrabajo = json.loads(webScraping.computrabajo)
    vacante = get_object_or_404(Vacante, nombre=nombreEmpresa)
    indicador = indicadorMarcaEmpleadora(nombreEmpresa)
    exp = [33, 39, 26, 77, 29, 51]
    pos = exp.index(webScraping.id)
    if pos == len(exp)-1:
        pos = -1
    
    empresaSiguiente = WebScraping.objects.get(id=exp[pos+1])
    # if not empresaSiguiente:
    #     empresaSiguiente = Salario.objects.first()
    empresaAnterior = WebScraping.objects.get(id=exp[pos-1])
    # if not empresaAnterior:
    #     empresaAnterior = Salario.objects.last()
   

    dicc = {
        'ambienteTrabajo': ambienteTrabajo,
        'salarioPrestaciones': salarioPrestaciones,
        'oportunidadesCarrera': oportunidadesCarrera,
        'directorGeneral': directorGeneral,
        'seguidores': seguidores,
        'porcentajeInstagram': seguidores.porcentajeInstagram,
        'porcentajeFacebook': seguidores.porcentajeFacebook,
        'porcentajeComputrabajo': seguidores.porcentajeComputrabajo,
        'computrabajo': computrabajo,
        'webScraping': webScraping,
        'vacante': vacante,
        'indicador': indicador,
        'empresaSiguiente': empresaSiguiente.nombre,
        'empresaAnterior': empresaAnterior.nombre,
    }
    return render(request, 'index.html', dicc)


   
