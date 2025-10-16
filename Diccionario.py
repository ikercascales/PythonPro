meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            'ROFL': 'Una respuesta a una broma', 
            'SHEESH': 'ligera desaprobación', 
            'CREEPY': 'Aterrador, siniestro', 
            'AGGRO': 'Ponerse agresivo/enojado'
            }
for i in range (5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(word, "signIfica:", meme_dict [word])
else:
    print('ESA PALABRA NO ESTA EN EL DICCIONARIO')
