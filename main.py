import requests
import folium

def geolocalizar_ip():
    ip = input("Ingrese la IP a localizar: ")

    # Consulta a la API
    # Uso de HTTP para la API gratuita, no es lo recomendable.
    respuesta = requests.get(f"http://ip-api.com/json/{ip}")
    datos = respuesta.json()
    # Muestra de datos por consola, para ver la latitud y longitud.
    print(datos)
    # Verifica si la API responde correctamente y si los datos estan disponibles.
    # Se guarda cada dato necesario en una variable.
    if datos['status'] == 'success':
        lat = datos['lat']
        lon = datos['lon']
        ciudad = datos['city']
        pais = datos['country']

        # Creación del mapa.
        mapa = folium.Map(
            # Centra el mapa en las coordenadas de la IP obtenida.
            location = [lat, lon],
            # Define el nivel de zoom inicial.
            # 13 es un zoom medio, útil para ciudades.
            zoom_start = 13
        )

        # Se crea y agrega un marcador al mapa.
        folium.Marker(
            # Coordenadas donde ira el marcador.
            location = [lat, lon],
            # Texto que aparece al hacer click.
            popup = f"{ip} - {ciudad}, {pais}",
            # Texto que aparece al pasar el mouse.
            tooltip = "Click para mas info."
        # Se añade el marcador al mapa.
        ).add_to(mapa)
        
        # Se guarda el mapa en u narchivo "html".
        mapa.save("mapa_ip.html")
    else:
        print("No se pudo localizar la IP.")


geolocalizar_ip()