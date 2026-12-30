from dataloader import readFromCsv

clubs = readFromCsv()



# league totals, and averages

def modelStats():
    

    totalMatches = 0
    totalHomeGoals = 0
    totalAwayGoals = 0

    for club in clubs:
        
        totalMatches += clubs[club]["homePlayed"]
        totalHomeGoals += clubs[club]["homeGoals"]
        totalAwayGoals += clubs[club]["awayGoals"]

    avgHomeGoals = totalHomeGoals / totalMatches
    avgAwayGoals = totalAwayGoals / totalMatches
    avgHomeConceded = avgAwayGoals
    avgAwayConceded = avgHomeGoals

    # strength ratings dict
    clubStrengths = {}

    for club in clubs:
        clubHomeGoals = clubs[club]["homeGoals"] / clubs[club]["homePlayed"]
        clubAwayGoals = clubs[club]["awayGoals"] / clubs[club]["awayPlayed"]
        clubHomeConceded = clubs[club]["homeConceded"] / clubs[club]["homePlayed"]
        clubAwayConceded = clubs[club]["awayConceded"] / clubs[club]["awayPlayed"]
        
        #assign empty dictionary for club
        clubStrengths[club] = {}
        
        clubStrengths[club]["homeAttack"] = clubHomeGoals / avgHomeGoals
        clubStrengths[club]["awayAttack"] = clubAwayGoals / avgAwayGoals
        clubStrengths[club]["homeDefence"] = clubHomeConceded / avgHomeConceded
        clubStrengths[club]["awayDefence"] = clubAwayConceded / avgAwayConceded
        
    return avgHomeGoals, avgAwayGoals, clubStrengths
        
