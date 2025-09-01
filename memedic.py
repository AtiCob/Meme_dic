meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Una forma de reirse",
            "AGGRO": "ponerse agresivo/enojado",
            "SHEESH": "ligera desaprobación",
            "ROFL": "una respuesta a una broma",
            }

palabra = input("Escribe una palabra que no entiendas:").upper()

if palabra in meme_dict.keys():
    print("El significado es:", meme_dict[palabra])
else:
    print("¡La palabra no se encuentra en el diccionario!")
