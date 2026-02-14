from .models import *
import json

def promediarInstagram():
    registros = WebScraping.objects.all()
    sumarPublicaciones = 0
    sumarSeguidores = 0
    cont = 0
    for i in registros:
        if i.instagram is not None:
            diccionario = json.loads(i.instagram)
            publicaciones = diccionario.get('publicaciones', None)
            seguidores = diccionario.get('seguidores', None)
            sumarPublicaciones = publicaciones + sumarPublicaciones
            sumarSeguidores = seguidores + sumarSeguidores
            cont = cont + 1
    return sumarPublicaciones//cont, sumarSeguidores//cont
def promediarFacebook():
    registro = WebScraping.objects.all()
    sumarMeGusta = 0
    sumarSeguidores = 0
    cont = 0
    for i in registro:
        if i.facebook is not None:
            diccionario = json.loads(i.facebook)
            meGusta = diccionario.get('meGusta', None)
            seguidores = diccionario.get('seguidores', None)
            sumarMeGusta = meGusta + sumarMeGusta
            sumarSeguidores = seguidores + sumarSeguidores
            cont = cont + 1
    return sumarMeGusta//cont, sumarSeguidores//cont 
def promediarComputrabajo():
    registro = WebScraping.objects.all()
    sumarSeguidores = 0
    sumarPunGeneral = 0
    cont = 0
    for i in registro:
        if i.computrabajo is not None:
            diccionario = json.loads(i.computrabajo)
            seguidores = diccionario.get('seguidores', None)
            punGeneral = diccionario.get('punGeneral', None)
            sumarSeguidores = seguidores + sumarSeguidores
            sumarPunGeneral = punGeneral + sumarPunGeneral
            cont = cont + 1
    return sumarSeguidores//cont, sumarPunGeneral/cont
def promediarSalario():
    registros = Salario.objects.all()
    contador = 0
    acumulador = 0
    for registro in registros:
        if registro.salario is not None:
            contador = contador + 1
            acumulador = acumulador + registro.salario
    return acumulador // contador
def llenarSalario():
    registros = Salario.objects.all()
    salarioPromedio = promediarSalario()
    for registro in registros:
        if registro.salario is not None:
            porcentaje = abs(int(((registro.salario-salarioPromedio)/salarioPromedio)*100))
            modificarSalario = Salario.objects.get(nombre=registro.nombre)
            modificarSalario.porcentaje = porcentaje
            if porcentaje == 0:
                modificarSalario.promedio = 'igual'
            elif registro.salario >= salarioPromedio:
                modificarSalario.promedio = 'superior'
            else:
                modificarSalario.promedio = 'inferior'
            modificarSalario.save()
def promediarAmbienteTrabajo():
    registros = WebScraping.objects.all()
    contador = 0
    acumulador = 0
    for registro in registros:
        if registro.computrabajo is not None:
            ambienteTrabajo = json.loads(registro.computrabajo)['ambienteTrabajo']
            acumulador = acumulador + ambienteTrabajo
            contador = contador + 1
    return round(acumulador/contador, 2)
def llenarAmbienteTrabajo():
    registros = WebScraping.objects.all()
    ambienteTrabajoPromedio = promediarAmbienteTrabajo()
    for registro in registros:
        if registro.computrabajo is not None:
            ambienteTrabajo = json.loads(registro.computrabajo)['ambienteTrabajo']
            porcentaje = abs(int(((ambienteTrabajo-ambienteTrabajoPromedio)/ambienteTrabajoPromedio)*100))
            if porcentaje == 0:
                miModelo = AmbienteTrabajo(
                    nombre = registro.nombre,
                    ambienteTrabajo = ambienteTrabajo,
                    promedio = 'igual',
                    porcentaje = porcentaje
                )
                miModelo.save()
            elif ambienteTrabajo >= ambienteTrabajoPromedio:
                miModelo = AmbienteTrabajo(
                    nombre = registro.nombre,
                    ambienteTrabajo = ambienteTrabajo,
                    promedio = 'superior',
                    porcentaje = porcentaje
                )
                miModelo.save()
            else:
                miModelo = AmbienteTrabajo(
                    nombre = registro.nombre,
                    ambienteTrabajo = ambienteTrabajo,
                    promedio = 'inferior',
                    porcentaje = porcentaje
                )
                miModelo.save()
def promediarSalarioPrestaciones():
    registros = WebScraping.objects.all()
    contador = 0
    acumulador = 0
    for registro in registros:
        if registro.computrabajo is not None:
            salarioPrestaciones = json.loads(registro.computrabajo)['salarioPrestaciones']
            acumulador = acumulador + salarioPrestaciones
            contador = contador + 1
    return round(acumulador/contador, 2)
def llenarSalarioPrestaciones():
    registros = WebScraping.objects.all()
    salarioPrestacionesPromedio = promediarSalarioPrestaciones()
    for registro in registros:
        if registro.computrabajo is not None:
            salarioPrestaciones = json.loads(registro.computrabajo)['salarioPrestaciones']
            porcentaje = abs(int(((salarioPrestaciones-salarioPrestacionesPromedio)/salarioPrestacionesPromedio)*100))
            if porcentaje == 0:
                miModelo = SalarioPrestaciones(
                    nombre = registro.nombre,
                    salarioPrestaciones = salarioPrestaciones,
                    promedio = 'igual',
                    porcentaje = porcentaje
                )
                miModelo.save()
            elif salarioPrestaciones >= salarioPrestacionesPromedio:
                miModelo = SalarioPrestaciones(
                    nombre = registro.nombre,
                    salarioPrestaciones = salarioPrestaciones,
                    promedio = 'superior',
                    porcentaje = porcentaje
                )
                miModelo.save()
            else:
                miModelo = SalarioPrestaciones(
                    nombre = registro.nombre,
                    salarioPrestaciones = salarioPrestaciones,
                    promedio = 'inferior',
                    porcentaje = porcentaje
                )
                miModelo.save()
def promediarOportunidadesCarrera():
    registros = WebScraping.objects.all()
    contador = 0
    acumulador = 0
    for registro in registros:
        if registro.computrabajo is not None:
            oportunidadesCarrera = json.loads(registro.computrabajo)['oportunidadesCarrera']
            acumulador = acumulador + oportunidadesCarrera
            contador = contador + 1
    return round(acumulador/contador, 2)
def llenarOportunidadesCarrera():
    registros = WebScraping.objects.all()
    oportunidadesCarreraPromedio = promediarOportunidadesCarrera()
    for registro in registros:
        if registro.computrabajo is not None:
            oportunidadesCarrera = json.loads(registro.computrabajo)['oportunidadesCarrera']
            porcentaje = abs(int(((oportunidadesCarrera-oportunidadesCarreraPromedio)/oportunidadesCarreraPromedio)*100))
            if porcentaje == 0:
                miModelo = OportunidadesCarrera(
                    nombre = registro.nombre,
                    oportunidadesCarrera = oportunidadesCarrera,
                    promedio = 'igual',
                    porcentaje = porcentaje
                )
                miModelo.save()
            elif oportunidadesCarrera >= oportunidadesCarreraPromedio:
                miModelo = OportunidadesCarrera(
                    nombre = registro.nombre,
                    oportunidadesCarrera = oportunidadesCarrera,
                    promedio = 'superior',
                    porcentaje = porcentaje
                )
                miModelo.save()
            else:
                miModelo = OportunidadesCarrera(
                    nombre = registro.nombre,
                    oportunidadesCarrera = oportunidadesCarrera,
                    promedio = 'inferior',
                    porcentaje = porcentaje
                )
                miModelo.save()
def promediarDirectorGeneral():
    registros = WebScraping.objects.all()
    contador = 0
    acumulador = 0
    for registro in registros:
        if registro.computrabajo is not None:
            directorGeneral = json.loads(registro.computrabajo)['directorGeneral']
            acumulador = acumulador + directorGeneral
            contador = contador + 1
    return round(acumulador/contador, 2)
def llenarDirectorGeneral():
    registros = WebScraping.objects.all()
    directorGeneralPromedio = promediarDirectorGeneral()
    for registro in registros:
        if registro.computrabajo is not None:
            directorGeneral = json.loads(registro.computrabajo)['directorGeneral']
            porcentaje = abs(int(((directorGeneral-directorGeneralPromedio)/directorGeneralPromedio)*100))
            if porcentaje == 0:
                miModelo = DirectorGeneral(
                    nombre = registro.nombre,
                    directorGeneral = directorGeneral,
                    promedio = 'igual',
                    porcentaje = porcentaje
                )
                miModelo.save()
            elif directorGeneral >= directorGeneralPromedio:
                miModelo = DirectorGeneral(
                    nombre = registro.nombre,
                    directorGeneral = directorGeneral,
                    promedio = 'superior',
                    porcentaje = porcentaje
                )
                miModelo.save()
            else:
                miModelo = DirectorGeneral(
                    nombre = registro.nombre,
                    directorGeneral = directorGeneral,
                    promedio = 'inferior',
                    porcentaje = porcentaje
                )
                miModelo.save()
def totalSeguidores():
    registros = WebScraping.objects.all()
    for registro in registros:
        seguidoresInstagram = registro.instagram
        seguidoresFacebook = registro.facebook
        seguidoresComputrabajo = registro.computrabajo
        seguidoresLista = [seguidoresInstagram, seguidoresFacebook, seguidoresComputrabajo]
        acumulador = 0
        for seguidores in seguidoresLista:
            if seguidores is not None:
                acumulador = acumulador + json.loads(seguidores)['seguidores']
        miModelo = Seguidores(
            nombre = registro.nombre,
            totalSeguidores = acumulador
        )
        miModelo.save()
def promediarSeguidores():
    registros = WebScraping.objects.all()
    totalSeguidores = Seguidores.objects.all()
    for registro, total in zip(registros, totalSeguidores):
        seguidoresInstagram = registro.instagram
        seguidoresFacebook = registro.facebook
        seguidoresComputrabajo = registro.computrabajo
        seguidoresLista = [seguidoresInstagram, seguidoresFacebook, seguidoresComputrabajo]
        modificarSeguidores = Seguidores.objects.get(nombre=registro.nombre)
        for i in range(3):
            if seguidoresLista[i] is not None:
                porcentaje = (json.loads(seguidoresLista[i])['seguidores']*100)/total.totalSeguidores
                
                porcentaje = round(porcentaje, 2)
                print(porcentaje)
                if i == 0:
                    modificarSeguidores.porcentajeInstagram = porcentaje
                elif i == 1:
                    modificarSeguidores.porcentajeFacebook = porcentaje
                else:
                    modificarSeguidores.porcentajeComputrabajo = porcentaje
        modificarSeguidores.save()
def promediarVacante():
    registros = Vacante.objects.all()
    acumulador = 0
    for registro in registros:
        vacantes = registro.vacantes
        acumulador = acumulador + vacantes
    return acumulador//len(registros)
def llenarVacante():
    registros = Vacante.objects.all()
    vacantePromedio = promediarVacante()
    for registro in registros:
        porcentaje = abs(int(((registro.vacantes-vacantePromedio)/vacantePromedio)*100))
        modificarVacante = Vacante.objects.get(nombre=registro.nombre)
        modificarVacante.porcentaje = porcentaje
        if porcentaje == 0:
            modificarVacante.promedio = 'igual'
        elif registro.vacantes >= vacantePromedio:
            modificarVacante.promedio = 'superior'
        else:
            modificarVacante.promedio = 'inferior'
        modificarVacante.save()
def indicadorMarcaEmpleadora(nombreEmpresa):
    vacante = Vacante.objects.get(nombre=nombreEmpresa)
    ambienteTrabajo = AmbienteTrabajo.objects.get(nombre=nombreEmpresa)
    salarioPrestaciones = SalarioPrestaciones.objects.get(nombre=nombreEmpresa)
    oportunidadesCarrera = OportunidadesCarrera.objects.get(nombre=nombreEmpresa)
    directorGeneral = DirectorGeneral.objects.get(nombre=nombreEmpresa)
    # empresa = WebScraping.objects.get(name=nombreEmpresa)
    # meGusta, seguidoresFacebook = promediarFacebook()
    # publicaciones, seguidoresInstagram = promediarInstagram()
    # seguidoresComputrabajo, punGeneral = promediarComputrabajo()
    modelsLista = [vacante, ambienteTrabajo, salarioPrestaciones, oportunidadesCarrera, directorGeneral]
    puntos = 5.0
    for model in modelsLista:
        if model.promedio == 'inferior':
            puntos = puntos - 0.2
    return round(puntos, 3)
def comparar(string1, string2):
    str1 = set(string1.split()) 
    str2 = set(string2.split())  
    for palabra in str2:
        if palabra in str1:
            return True
    return False
def asignarMacrosector():
    registros = Usuario.objects.all()
    archivo = open('empresas.csv', encoding='utf-8')
    contenido = archivo.readlines() 
    cont = 0
    for registro in registros:
        nombre = registro.nombre
        for i in range(1, len(contenido)):
            eliminarSalto = contenido[i].strip()
            hacerLista = eliminarSalto.split(',')
            if hacerLista[1].find(nombre) != -1:
                macrosector = hacerLista[7]
                print(f'{nombre} {macrosector}')
                cont = cont + 1
                print(cont)
                break
            else:
                if comparar(hacerLista[1], nombre):
                    macrosector = hacerLista[7]
                    print(f'{nombre} {macrosector}')
                    cont = cont + 1
                    print(cont)
                    break
                    
    























    
