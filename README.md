# Geolocalización de IP con Python.

    -- Este script permite ingresar una dirección IP y obtener su ubicación aproximada en un 
    mapa interactivo.


## Requisitos.

    -- Dependencias:

        - requests
        - folium

    -- Instalación:

        pip install requests folium


## Como usar.

    1 - Ejecución del script:

        python main.py

    2 - Ingresar una IP cuando se te pida(Ejemplo: 8.8.8.8).
    3 - Se genera un archivo "mapa_ip.html"
    4 - Abre ese archivo en el navegador para ver la ubicación.


## Como funciona.

    -- Usa la API de "ip-api.com" para obtener los datos de geolocalización.
    -- Muestra la ubicación en un mapa usando la libreria "Folium".


## Nota.

    -- La ubicación es aproximada.
    -- La API tiene limites y usa "HTTP"(no recomendado para producción).