game = {
    "name": "Chess",
    "wins": 10,
    "losses": 2
}

game.update({"wins": 15, "draws": 3})

game.pop("losses")

game["total"] = game["wins"] + game["draws"]

for key, value in game.items():
    print(key, ":", value)