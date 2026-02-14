from .models import *
import requests
def llenarUsuario():
    cont = 0
    for i in range(77, 90):
        cont = cont + 1
        print(cont)
        usuario = getMagneto(i+1)
        if usuario[1]!=None and usuario[2]!=None and usuario[3]!=None:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
                modificarUsuario.usuarioInstagram = usuario[1]
                modificarUsuario.usuarioFacebook = usuario[2]
                modificarUsuario.usuarioComputrabajo = usuario[3]
                modificarUsuario.save()
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0],
                    usuarioInstagram = usuario[1],
                    usuarioFacebook = usuario[2],
                    usuarioComputrabajo = usuario[3]
                )
                miModelo.save()
        elif usuario[1]==None and usuario[2]==None and usuario[3]==None:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0]
                )
                miModelo.save()
        elif usuario[1]==None and usuario[2]==None:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
                modificarUsuario.usuarioComputrabajo = usuario[3]
                modificarUsuario.save()
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0],
                    usuarioComputrabajo = usuario[3]
                )
                miModelo.save()
        elif usuario[1]==None and usuario[3]==None:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
                modificarUsuario.usuarioFacebook = usuario[2]
                modificarUsuario.save()
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0],
                    usuarioFacebook = usuario[2]
                )
                miModelo.save()
        elif usuario[2]==None and usuario[3]==None:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
                modificarUsuario.usuarioInstagram = usuario[1]
                modificarUsuario.save()
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0],
                    usuarioInstagram = usuario[1]
                )
                miModelo.save()
        elif usuario[1]!=None and usuario[2]!=None:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
                modificarUsuario.usuarioInstagram = usuario[1]
                modificarUsuario.usuarioFacebook = usuario[2]
                modificarUsuario.save()
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0],
                    usuarioInstagram = usuario[1],
                    usuarioFacebook = usuario[2]
                )
                miModelo.save()
        elif usuario[1]!=None and usuario[3]!=None:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
                modificarUsuario.usuarioInstagram = usuario[1]
                modificarUsuario.usuarioComputrabajo = usuario[3]
                modificarUsuario.save()
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0],
                    usuarioInstagram = usuario[1],
                    usuarioComputrabajo = usuario[3]
                )
                miModelo.save()
        else:
            try:
                modificarUsuario = Usuario.objects.get(nombre=usuario[0])
                modificarUsuario.usuarioFacebook = usuario[2]
                modificarUsuario.usuarioComputrabajo = usuario[3]
                modificarUsuario.save()
            except Usuario.DoesNotExist:
                miModelo = Usuario(
                    nombre = usuario[0],
                    usuarioFacebook = usuario[2],
                    usuarioComputrabajo = usuario[3]
                )
                miModelo.save()
def llenarSalario():
    registros = Usuario.objects.all()
    cont = 0
    for registro in registros:
        print(cont)
        cont = cont + 1
        nombre = registro.nombre
        print(nombre)
        usuarioComputrabajo = registro.usuarioComputrabajo
        if usuarioComputrabajo != None:
            if usuarioComputrabajo.find('empresas/acerca-de-') != -1 or usuarioComputrabajo.find('/') == -1:
                if usuarioComputrabajo.find('empresas/acerca-de-') != -1:
                    usuario = usuarioComputrabajo.replace('acerca-de', 'salarios-en')
                else:
                    usuario = f'{usuarioComputrabajo}/salarios'
                url = f'https://co.computrabajo.com/{usuario}'
                driver = Webdriver()
                driver.get(url)
                acumulador = 0
                contador = 0
                entrar = False
                while True:
                    salarios = driver.find_elements('//div[3]/div[1]/div/div/div[2]/p')
                    if salarios != []:
                        entrar = True
                        for i in salarios:
                            salario = i.text[2:].replace('.', '')
                            if salario.find('al mes') != -1:
                                salario = cortar(salario, 'al mes')
                            print(int(salario))
                            acumulador = acumulador + int(salario)
                            contador = contador + 1
                    else:
                        break
                    try: 
                        driver.implicitly_wait()
                        driver.click('//a[@id="nextPage"]/span[2]') 
                    except NoSuchElementException:
                        break
                if entrar == True:
                    salarioPromedio = acumulador // contador
                    instanciaSalario = Salario(
                        nombre = nombre,
                        salario = salarioPromedio
                    )
                    instanciaSalario.save()
                else:
                    CrearSalario(nombre)
            else:
                CrearSalario(nombre)
        else:
            CrearSalario(nombre)
def CrearSalario(nombre):
    instanciaSalario = Salario(
        nombre = nombre
    )
    instanciaSalario.save()
def llenarMagneto():
    registros = Usuario.objects.all()
    driver = Webdriver()
    for i in range(73, 77):
        url = 'https://www.magneto365.com/co/empresas'
        driver.get(url)
        driver.implicitly_wait()
        driver.click(f'//div[1]/section/main/div/a[{i+1}]/span[@class="generalCard_logo__HcMti"]')
        try:
            magneto = driver.find_element('//div[1]/section/div[3]/div[2]/div[1]/div[1]/p')
            print(magneto.text)
            if magneto.text != '':
                if magneto.text.find('resultado') != -1:
                    numVacantes = cortar(magneto.text, 'resultado')
                    print(numVacantes)
                else:
                    numVacantes = magneto.text
                miModelo = Vacante(
                    nombre = registros[i],
                    vacantes = numVacantes
                )
                miModelo.save()
        except NoSuchElementException:
            print(None)
def llenarLinkedin():
    driver = Webdriver()
    registros = Usuario.objects.all()
    for registro in registros:
        buscarLinkedin = f'Linkedin de {registro.nombre}'
        url = next(search(buscarLinkedin, start=0, pause=2))
        print(url)
        driver.get(url)
        driver.implicitly_wait()
        driver.click('//div[4]/div/div/section/div/div/div/div[1]/button')
        driver.send_keys()
        driver.implicitly_wait()
        driver.click('//div[4]/div/div/section/div/div/form/div[2]/button')
        driver.implicitly_wait()
        #//div/div/div[1]/button[@class="sc-bdnxRM DRUpX sc-kEqXSa"]
        try: 

            driver.click('//div/div/div[1]/button[@class="sc-bdnxRM DRUpX sc-kEqXSa"]')
            driver.click('//div/div/div[1]/div/div[3]/div/ul/li[1]/a[@class="ChallengeSelectableOverlay__StyledElement-sc-6lu34v-0 jyvUcV"]')
            #/html/body/div/div/div[1]/div/div[3]/div/ul/li[1]/a
            #/html/body/div/div/div[1]/div/div[3]/div/ul/li[1]/a
            #ChallengeSelectableOverlay__StyledElement-sc-6lu34v-0 jyvUcV
        except NoSuchElementException:
            print('No verificar')
        try:
            #/html/body/main/section[1]/section/div/div[2]/div[1]/h2
            #//div[2]/div[1]/div[2]/div/div/div[1]
            sector = driver.find_element('//div[2]/div[1]/div[2]/div/div/div[1]')
            #seguidores = driver.find_element('//section[1]/section/div/div[2]/div[1]/h3')
            print(sector.text)
            #print(seguidores.text)
        except NoSuchElementException:
            print(None)
import undetected_chromedriver as uc
from bs4 import BeautifulSoup as bs
# def getLinkedin():
#     # browser = uc.Chrome()
#     # driver = Webdriver()
#     registros = Usuario.objects.all()
#     for i, registro in enumerate(elementos):
#     if i < len(elementos) - 1:
#         print(elemento, end=', ')
#     else:
#         print(elemento)
    # for registro in registros:

    #     buscarLinkedin = f'Linkedin de {registro.nombre}'
    #     url = next(search(buscarLinkedin, start=0, pause=2))
    #     print(url)
    #     browser.get(url)
    #     browser.implicitly_wait(10)
    #     browser.find_element("xpath", '//div/div/section/button/icon[@class="contextual-sign-in-modal__modal-dismiss-icon lazy-loaded"]').click()
    #     html = browser.page_source
    #     soup = bs(html, 'lxml')
    #     print(soup)

        # try:
        #     driver.click('//div/div/section/button/icon[@class="contextual-sign-in-modal__modal-dismiss-icon lazy-loaded"]')
        #     sector = driver.find_element('//section[1]/section/div/div[2]/div[1]/h2')
        #     print(f'******************{sector.text}')
        # except NoSuchElementException:
        #     try:
        #         sector = driver.find_element('//section[1]/section/div/div[2]/div[1]/h2')
        #         print(f'******************{sector.text}')
        #     except NoSuchElementException:
        #         print(f'******************None')
        

      
            
    



