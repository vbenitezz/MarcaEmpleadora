from django.db import models
import json
from django.db.models.signals import post_save 
from .webScraping import *

class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    macrosector = models.CharField(max_length=20, null=True)
    usuarioComputrabajo = models.CharField(max_length=100, blank=True, null=True)
    usuarioInstagram = models.CharField(max_length=100, blank=True, null=True)
    usuarioFacebook = models.CharField(max_length=100, blank=True, null=True)
    def __str__(self):
        return self.nombre
class WebScraping(models.Model):
    nombre = models.CharField(max_length=100)
    instagram = models.JSONField(blank=True, null=True)
    facebook = models.JSONField(blank=True, null=True)
    computrabajo = models.JSONField(blank=True, null=True)
    acercaDe = models.TextField(null=True)
class Salario(models.Model):
    nombre = models.CharField(max_length=100)
    salario = models.IntegerField(null=True)
    promedio = models.CharField(max_length=20, null=True)
    porcentaje = models.IntegerField(null=True)
class AmbienteTrabajo(models.Model):
    nombre = models.CharField(max_length=100)
    ambienteTrabajo = models.FloatField(null=True)
    promedio = models.CharField(max_length=20, null=True)
    porcentaje = models.IntegerField(null=True)
class SalarioPrestaciones(models.Model):
    nombre = models.CharField(max_length=100)
    salarioPrestaciones = models.FloatField(null=True)
    promedio = models.CharField(max_length=20, null=True)
    porcentaje = models.IntegerField(null=True)
class OportunidadesCarrera(models.Model):
    nombre = models.CharField(max_length=100)
    oportunidadesCarrera = models.FloatField(null=True)
    promedio = models.CharField(max_length=20, null=True)
    porcentaje = models.IntegerField(null=True)
class DirectorGeneral(models.Model):
    nombre = models.CharField(max_length=100)
    directorGeneral = models.FloatField(null=True)
    promedio = models.CharField(max_length=20, null=True)
    porcentaje = models.IntegerField(null=True)
class Seguidores(models.Model):
    nombre = models.CharField(max_length=100)
    totalSeguidores = models.IntegerField(null=True)
    porcentajeInstagram = models.FloatField(null=True)
    porcentajeFacebook = models.FloatField(null=True)
    porcentajeComputrabajo = models.FloatField(null=True)
class Vacante(models.Model):
    nombre = models.CharField(max_length=100)
    vacantes = models.IntegerField(null=True)
    promedio = models.CharField(max_length=20, null=True)
    porcentaje = models.IntegerField(null=True)
class Linkedin(models.Model):
    nombre = models.CharField(max_length=100)
    sector = models.CharField(max_length=30, null=True)
    seguidores = models.IntegerField(null=True)
def activarWebScraping(sender, instance, **kwargs):
    if instance.usuarioComputrabajo != None:
        acercaDe = getAcercaDe(instance.usuarioComputrabajo)
    else:
        acercaDe = None
    if instance.usuarioComputrabajo != None:
        computrabajo = getComputrabajo(instance.usuarioComputrabajo)
    else:
        computrabajo = None
    if instance.usuarioInstagram != None:
        instagram = getInstagram(instance.usuarioInstagram)
    else:
        instagram = None
    if instance.usuarioFacebook != None:
        facebook = getFacebook(instance.usuarioFacebook)
    else:
        facebook = None
    print(f'Acerca de: {acercaDe}')
    print(f'Computrabajo: {computrabajo}')
    print(f'Instagram: {instagram}')
    print(f'Facebook: {facebook}')  
    if acercaDe!=None and computrabajo!=None and instagram!=None and facebook!=None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                }),
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                }),
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                }),
                acercaDe = acercaDe
            )
            instanciaWebScraping.save()
    elif acercaDe==None and computrabajo==None and instagram==None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre
            )
            instanciaWebScraping.save()
    elif acercaDe!=None and computrabajo!=None and instagram!=None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                }),
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                }),
                acercaDe = acercaDe
            )
            instanciaWebScraping.save()
    elif acercaDe==None and computrabajo!=None and instagram!=None and facebook!=None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                }),
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                }),
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                })
            )
            instanciaWebScraping.save()
    elif acercaDe!=None and computrabajo==None and instagram!=None and facebook!=None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                acercaDe = acercaDe,
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                }),
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                })
            )
            instanciaWebScraping.save()
    elif acercaDe!=None and computrabajo!=None and instagram==None and facebook!=None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                acercaDe = acercaDe,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                }),
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                })
            )
            instanciaWebScraping.save()
    elif acercaDe!=None and computrabajo!=None and instagram==None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                }),
                acercaDe = acercaDe
            )
            instanciaWebScraping.save()
    elif acercaDe!=None and computrabajo==None and instagram!=None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                }),
                acercaDe = acercaDe
            )
            instanciaWebScraping.save()
    elif acercaDe!=None and computrabajo==None and instagram==None and facebook!=None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                }),
                acercaDe = acercaDe
            )
            instanciaWebScraping.save()
    elif acercaDe==None and computrabajo!=None and instagram!=None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                }),
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                })
            )
            instanciaWebScraping.save()
    elif acercaDe==None and computrabajo!=None and instagram==None and facebook!=None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                }),
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                })
            )
            instanciaWebScraping.save()
    elif acercaDe==None and computrabajo==None and instagram!=None and facebook!=None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                }),
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                })
            )
            instanciaWebScraping.save()
    elif acercaDe!=None and computrabajo==None and instagram==None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.acercaDe = acercaDe
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                acercaDe = acercaDe
            )
            instanciaWebScraping.save()
    elif acercaDe==None and computrabajo!=None and instagram==None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.computrabajo = json.dumps({
                "seguidores": computrabajo[0],
                "estrellas": computrabajo[1],
                "evaluaciones": computrabajo[2],
                "porCinco": computrabajo[3],
                "porCuatro": computrabajo[4],
                "porTres": computrabajo[5],
                "porDos": computrabajo[6],
                "porUna": computrabajo[7],
                "ambienteTrabajo": computrabajo[8],
                "salarioPrestaciones": computrabajo[9],
                "oportunidadesCarrera": computrabajo[10],
                "directorGeneral": computrabajo[11],
                "porRecomiendan": computrabajo[12]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                computrabajo = json.dumps({
                    "seguidores": computrabajo[0],
                    "estrellas": computrabajo[1],
                    "evaluaciones": computrabajo[2],
                    "porCinco": computrabajo[3],
                    "porCuatro": computrabajo[4],
                    "porTres": computrabajo[5],
                    "porDos": computrabajo[6],
                    "porUna": computrabajo[7],
                    "ambienteTrabajo": computrabajo[8],
                    "salarioPrestaciones": computrabajo[9],
                    "oportunidadesCarrera": computrabajo[10],
                    "directorGeneral": computrabajo[11],
                    "porRecomiendan": computrabajo[12]
                })
            )
            instanciaWebScraping.save()
    elif acercaDe==None and computrabajo==None and instagram!=None and facebook==None:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.instagram = json.dumps({
                "publicaciones": instagram[0],
                "seguidores": instagram[1],
                "seguidos": instagram[2]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                instagram = json.dumps({
                    "publicaciones": instagram[0],
                    "seguidores": instagram[1],
                    "seguidos": instagram[2]
                })
            )
            instanciaWebScraping.save()
    else:
        try:
            modificarWebScraping = WebScraping.objects.get(nombre=instance.nombre)
            modificarWebScraping.facebook = json.dumps({
                "meGusta": facebook[0],
                "seguidores": facebook[1]
            })
            modificarWebScraping.save()
        except WebScraping.DoesNotExist:
            instanciaWebScraping = WebScraping(
                nombre = instance.nombre,
                facebook = json.dumps({
                    "meGusta": facebook[0],
                    "seguidores": facebook[1]
                })
            )
            instanciaWebScraping.save() 
post_save.connect(activarWebScraping, sender=Usuario)