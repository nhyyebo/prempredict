import csv 

results = "data/results.csv"

def readFromCsv():

    clubs = {}

    with open(results, mode="r", newline="", encoding="utf-8") as file:
        reader= csv.DictReader(file)
        

        for row in reader:
            HomeTeam = row["HomeTeam"]
            AwayTeam = row["AwayTeam"]

            for team in (HomeTeam, AwayTeam):
                if team not in clubs:
                    clubs[team] = {
                        "homePlayed": 0, "awayPlayed": 0,
                        "homeGoals": 0, "awayGoals": 0,
                        "homeConceded": 0, "awayConceded": 0,
                        "wins": 0, "draws": 0, "losses": 0
                        }

            

            clubs[HomeTeam]["homePlayed"]  += 1
            clubs[AwayTeam]["awayPlayed"]  += 1

            clubs[HomeTeam]["homeGoals"]  += int(row["FTHG"])
            clubs[AwayTeam]["awayGoals"]  += int(row["FTAG"])

            clubs[HomeTeam]["homeConceded"] += int(row["FTAG"])
            clubs[AwayTeam]["awayConceded"] += int(row["FTHG"])

            if row["FTR"] == "H":
                clubs[HomeTeam]["wins"]  +=1 
                clubs[AwayTeam]["losses"] +=1
            elif row["FTR"] == "A":
                clubs[AwayTeam]["wins"] +=1
                clubs[HomeTeam]["losses"] +=1
            else:
                clubs[HomeTeam]["draws"] +=1
                clubs[AwayTeam]["draws"] +=1

        return clubs


