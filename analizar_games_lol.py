import requests
import pandas as pd

api_key = {
    "X-Riot-Token": "RGAPI-245effc3-e4ee-4395-a4da-93428f2cefdd" # <-- Pon tu API Key vigente aquí
}

url = "https://europe.api.riotgames.com/riot/account/v1/accounts/by-riot-id/chiburruso/NMTLC"
respuesta = requests.get(url, headers=api_key)

if respuesta.status_code == 200:
    puuid = respuesta.json()["puuid"]
    url_partidas = f"https://europe.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?start=0&count=20"
    respuesta_partidas = requests.get(url_partidas, headers=api_key)

    if respuesta_partidas.status_code == 200:
        datos_partidas = respuesta_partidas.json()
        print(f"Descargando datos profundos 5v5 de {len(datos_partidas)} partidas...")

        mis_estadisticas = []
        roles_validos = ["TOP", "JUNGLE", "MIDDLE", "BOTTOM", "UTILITY"]

        for partida in datos_partidas:
            url_meta = f"https://europe.api.riotgames.com/lol/match/v5/matches/{partida}"
            resp_meta = requests.get(url_meta, headers=api_key)

            if resp_meta.status_code == 200:
                participantes = resp_meta.json()["info"]["participants"]
                
                mi_equipo = None
                datos_fila = {}

                # 1. Localizarte a ti, tus objetos y tus runas
                for p in participantes:
                    if p["puuid"] == puuid:
                        mi_rol = p["teamPosition"]
                        if mi_rol not in roles_validos:
                            mi_rol = "JUNGLE"
                        mi_equipo = p["teamId"]

                        # Extraer Runa Principal (Keystone) y Rama Secundaria
                        try:
                            keystone = p["perks"]["styles"][0]["selections"][0]["perk"]
                            sec_tree = p["perks"]["styles"][1]["style"]
                        except (KeyError, IndexError):
                            keystone = 8005
                            sec_tree = 8100

                        datos_fila = {
                            "my_champion": p["championName"],
                            "my_role": mi_rol,
                            "victory": int(p["win"]),
                            "item0": p["item0"],
                            "item1": p["item1"],
                            "item2": p["item2"],
                            "item3": p["item3"],
                            "item4": p["item4"],
                            "item5": p["item5"],
                            "keystone": keystone,
                            "secondary_tree": sec_tree
                        }
                        break

                if not datos_fila:
                    continue

                # Inicializar las 10 posiciones del mapa por si es un modo sin roles fijos
                for r in roles_validos:
                    datos_fila[f"ally_{r}"] = "None"
                    datos_fila[f"enemy_{r}"] = "None"

                # 2. Rellenar los 5 aliados y los 5 enemigos
                for p in participantes:
                    rol_p = p["teamPosition"]
                    if rol_p in roles_validos:
                        if p["teamId"] == mi_equipo:
                            datos_fila[f"ally_{rol_p}"] = p["championName"]
                        else:
                            datos_fila[f"enemy_{rol_p}"] = p["championName"]

                mis_estadisticas.append(datos_fila)

        tabla = pd.DataFrame(mis_estadisticas)
        tabla.to_csv("mis_estadisticas.csv", index=False)
        print("¡Archivo mis_estadisticas.csv generado con los 10 campeones, builds y runas!")
    else:
        print(f"Error al obtener partidas: {respuesta_partidas.status_code}")
else:
    print(f"Error al obtener PUUID: {respuesta.status_code}")