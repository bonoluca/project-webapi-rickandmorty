import requests , json , random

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

