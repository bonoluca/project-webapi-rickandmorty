import requests , json , random

welkeP_locatie = "https://rickandmortyapi.com/api/location?page=1"
while True:


    print("________________________________________________________")
    # -----------------------------------------------------------------------
    locatie_response_json = requests.get(welkeP_locatie).json()


    with open (r"project_webapi_rickandmorty_locatie.json", "w") as fp:
        json.dump(locatie_response_json, fp)
        print("data van locatie's is gedumpt !!")
    


    nummer = 1

    for locatieInfo in locatie_response_json["results"]:
        print("________________________________________________________")
        print('de naam van de locatie :')
        print(f'{nummer} : {locatieInfo["name"]}' )

        print('de dimension waar het zich bevind:')
        print(locatieInfo["dimension"] )
        nummer = nummer +1
        print("________________________________________________________")
    
    print("-------------------------------------------------------")
    vraagNextP = input('wil je naar volgende pagina gaan :').lower()

    if locatie_response_json["info"]["next"] == None:
        break

    if vraagNextP == "Ja".lower():
        welkeP_locatie = locatie_response_json["info"]["next"]
    else:
        break
