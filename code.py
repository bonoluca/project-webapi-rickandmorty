import requests , json , random

vraag_welke_info = input("over wat wil je meer info hebben de characters de locaties of de episodes :").lower()

if vraag_welke_info == "characters":
    while True:
        welke_charachter = input("naar welke character ben je opzoek ")
        print("________________________________________________________")
        url_character = f"https://rickandmortyapi.com/api/character/?name={welke_charachter}" 

        characters_response_json = requests.get(url_character).json()


        with open (r"project_webapi_rickandmorty_characters.json", "w") as fp:
            json.dump(characters_response_json, fp)
            print("data van characters is gedumpt !!")

        if "error" in characters_response_json:
            print("je hebt ongeldige woorden ingegeven probeer een naam uit de serie ")
            continue

        for character in characters_response_json["results"]:
            print(character["name"])

        print("________________________________________________________")

        vraag_meerinfocharacter = input("van welke character wil je meer info ").lower()

        for info in characters_response_json["results"]:
            if vraag_meerinfocharacter in info["name"].lower():
                print(f"zijn/haar id is {info["id"]}")
                print(f"zijn/haar naam is {info["name"]}")
                print(f"zijn/haar status is {info["status"]}")
                print(f"zijn/haar species is {info["species"] }")
                print(f"zijn/haar geslacht is {info["gender"]}")

                print('_____________________________________________')

elif vraag_welke_info == "locaties":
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

elif vraag_welke_info == "episodes":

    while True:
        welkeP_season =  input("naar welk season wil je gaan , je hebt er 6  :").upper()

        if "S" not in welkeP_season :
            welkeP_season = "S" + welkeP_season 

        if  welkeP_season[1] != "0":
            welkeP_season = "S0" + welkeP_season[1:]
        print("________________________________________________________")
        # -----------------------------------------------------------------------
        url_episodes =  f"https://rickandmortyapi.com/api/episode?episode={welkeP_season}"

        episode_response_json = requests.get(url_episodes).json()

        with open (r"project_webapi_rickandmorty_episode.json", "w") as fp:
            json.dump(episode_response_json, fp)
            print("data van episode's is gedumpt ")

            if "error" in episode_response_json :
                print("dit kan ik niet lezen probeer iets lijk dit :S01 je kan tot en met S06")
                continue

        for info_ep in episode_response_json["results"]:
            print(info_ep["episode"])
            print(info_ep["name"])
            print("__________________________")



        vraagMeer_infoEp = input("van welke ep wil je nu meer info :").upper()

        url_episode1 = f"https://rickandmortyapi.com/api/episode?episode={vraagMeer_infoEp}"

        episode_info = requests.get(url_episode1).json()

        with open (r"rickandmorty_episode.json", "w") as fp:
            json.dump(episode_info, fp)
            print(f"info van episode{vraagMeer_infoEp} is gedumpt ")

        if "error" in episode_info :
            print("dit kan ik niet lezen probeer iets lijk dit :S01E03")
            continue
        elif episode_info["info"]["count"] > 1 :
            print("dit kan ik niet lezen probeer iets lijk dit :S01E03")
            continue
        elif welkeP_season not in vraagMeer_infoEp:
            print("dit kan ik niet lezen probeer iets lijk dit :S01E03")
            continue

        for info1ep in episode_info["results"]:
            print("id :",info1ep["id"])
            print("name :",info1ep["name"])
            print("air_date :",info1ep["air_date"])
            print("episode :",info1ep["episode"])
            print("url :",info1ep["url"])
            print("created :",info1ep["created"])
else :
    print("je hebt foute info gegeven kies een van deze 3 de characters de locaties of de episodes ")



