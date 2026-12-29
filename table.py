from dataloader import readFromCsv

clubs = readFromCsv()

# print(len(clubs))

clubsDerived = []


# Create a list of dictionaries for the derived values:
# MP, GF, GA, GD, PTS 


for club in clubs:
    matchesPlayed = clubs[club]["homePlayed"] + clubs[club]["awayPlayed"]
    goalsFor = clubs[club]["homeGoals"] + clubs[club]["awayGoals"]
    goalsAgainst = clubs[club]["homeConceded"] + clubs[club]["awayConceded"]
    goalDifference = goalsFor - goalsAgainst
    points = (clubs[club]["wins"] * 3) + (clubs[club]["draws"])
    
    entry = {"team": club, 
             "matchesPlayed": matchesPlayed,
             "goalsFor": goalsFor,
             "goalsAgainst" : goalsAgainst,
             "goalDifference" : goalDifference,
             "points": points
             
             }
    
    clubsDerived.append(entry)
    
# Helper function returning the fields that essential for seperating tiebreaks.    

def tieField (club):
    return (club["points"], club["goalDifference"], club["goalsFor"] )

sortedTable = sorted(clubsDerived, key=tieField, reverse=True)

for club in sortedTable:
    print(club)
