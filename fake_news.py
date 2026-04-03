#  IBHWSS
# I = PROJECT 
# B = BUILDING
# H = HOW(STEP-BY-STEP)
# W = WHAT CONCEPT
# S = PSEUDO CODE STEP
# S = STRECHING ( ADD 3 NEW FEATURE FOR MAJOR PROJECT)

#FAKE NEWS HEADLINE GENERATOR

import random
 
 #create subjects
persons = ["Prime Minister", "Bollywood Actor", "Cricket Player", "Scientist", "Businessman"]
places = ["Delhi", "Mumbai", "New York", "London", "Tokyo"]
actions = ["launches", "bans", "discovers", "buys", "destroys"]
things = ["new technology", "mysterious planet", "AI robot", "ancient temple", "secret project"]
 
 
 # 3 start the headlines generation loop
while True :
    person = random.choice(persons)
    place = random.choice(places)
    action = random.choice(actions)
    thing = random.choice(things)
     
     
    headline = f"BREAKING NEWS: {person} in {place} {action} {thing}"
    print("\n" + headline)
 
    user_input =input("\nDo you want another headline(yes/no):").strip().lower()
    if user_input == "no":
        break

print("\n Thanks for using the Fake News Headline Generator .Have a Fun day")

