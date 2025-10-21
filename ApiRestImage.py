import json
import requests

escritura = False


# definir la ulr de la Api:
def apiServiceImg():
    url = "https://adilappiam.000webhostapp.com/scar/rest/getImagenes.php"
    cacheMemory = "/home/adil/PycharmProjects/pythonProject2/BC/rostro/"
    # realizar la solicitud Get al API:
    response = requests.get(url)
    # comprobar la respuesta del Api Service:
    if response.status_code == 200:
        imagesList = response.json()
        print(imagesList)
        urlimgs = "https://adilappiam.000webhostapp.com/scar/img"
        for image in imagesList.values():
            urlimg = f"{urlimgs}/{image}"
            img_response = requests.get(urlimg)
            if img_response.status_code == 200:
                with open(cacheMemory + image, 'wb') as file:
                    file.write(img_response.content)
                print("ok")
            else:
                print("no")


def openNewFile(nombref):
    try:
        pf = open(nombref, 'w')
        print("fichero abierto con exito")
    except FileNotFoundError:
        pf = open(nombref, "w")
        print("fichero no existe pero ha sido creado con exito")

    return pf


def writeInFile(pf, data):
    try:
        json.dump(data, pf, indent=2)
    except IOError:
        print("error de escritura de datos")


def CargarBCFichero():
    # definir el nombre del fichero textual donde se almancenan los datos:
    nombreF = "personaDatatext.json"
    # definir variable para controlar las veces de escritura en fichero:
    global escritura
    # definir la direccion url del Api Rest:
    urlBc = "https://adilappiam.000webhostapp.com/scar/rest/get.php"
    # Realizar la solicitud APi Rest:
    response = requests.get(urlBc)
    # Comprobar la conexion con el Api Rest:
    if response.status_code == 200:
        print("conexion establecido con exito")
        persona = response.json()
        pf = openNewFile(nombreF)
        # print(persona)
        if escritura is False:
            print(persona)
            writeInFile(pf, persona)
            print("dentroooooooooooooooooooooooooooo")
            escritura = True

    else:
        print("fallo de conexion")


apiServiceImg()
CargarBCFichero()
