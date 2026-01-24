import requests , json , random

while True:
    welkeP_season =  input("naar welk season wil je gaan , je hebt er 5  :").upper()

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
            print("dit kan ik niet lezen probeer iets lijk dit :S01 je kan tot en met S05")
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

