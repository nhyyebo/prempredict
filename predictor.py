from model import modelStats
import math

avgHomeGoals, avgAwayGoals, clubStrengths = modelStats()

#home expected goals helper function
def homeExp(homeAttack, awayDefence):
    home = homeAttack * awayDefence * avgHomeGoals
    
    return home

#away expected goals helper function
def awayExp(awayAttack, homeDefence):
    away = awayAttack * homeDefence * avgAwayGoals
    
    return away

def poisson(lam, k):
    value = (math.exp(-lam) * (lam ** k)) / math.factorial(k)
    
    return value

def matchPredict(lamHome, lamAway):
    homeWin = 0
    draw = 0
    awayWin = 0
    
    #i stands for home teams goals
    #j stands for away teams goals
    for i in range(11):
        for j in range(11):
            homeProb = poisson(lamHome, i)
            awayProb = poisson(lamAway, j)
            
            scoreProb = homeProb * awayProb
            
            if  i > j:
                homeWin += scoreProb
            elif i < j:
                awayWin += scoreProb
            else:
                draw += scoreProb
                
    return homeWin, draw, awayWin


homeWin, draw, awayWin = matchPredict(2.69, 1.93)

print(homeWin, draw, awayWin)

# test chelsea (A) v coventry (H)

# print("Coventry Expected Goals: ")

# coventry = homeExp(clubStrengths["Coventry"]["homeAttack"], clubStrengths["Chelsea"]["awayDefence"])

# print(coventry)

# print("Chelsea Expected Goals ")

# chelsea = awayExp(clubStrengths["Chelsea"]["awayAttack"], clubStrengths["Coventry"]["homeDefence"])

# print(chelsea)
                                                                                                                                                                                                                                                                                                                                                                        