gym = input("You have gymnastics today, what event do you want to start on?")
if gym == "floor" or gym == "Floor" or gym == "FLOOR":
    floor = input("Do you want to work on routines or tumbling?")
    if floor == "routines" or floor == "routine":
        print("You stick your routine!")
    elif floor == "tumbling":
        print("You stick your landings!")
    else:
            print("I'm sorry, that wasn't one of your options.")
elif gym == "bars" or gym == "Bars" or gym == "BARS":
    bars = input("Do you want to work on your skills or routines?")
    if bars == "skills" or bars == "skill":
        print("You learned a new skill!")
    elif bars == "routines" or bars == "routine":
        print("You stick the landing!")
    else:
            print("I'm sorry, that wasn't one of your options.")
elif gym == "Vault" or gym == "vault" or gym == "VAULT":
    vault = input("Do you want to work on drills or vaults?")
    if vault == "drills" or vault == "drill":
        print("Your exuasted after taking some amazing turns!")
    elif vault == "vaults" or vault == "vault":
        print("You stuck your vault!")
    else:
            print("I'm sorry, that wasn't one of your options.")
elif gym == "Beam" or gym == "beam" or gym == "BEAM":
    beam = input("Do you want to work on skills or routines?")
    if beam == "skills" or beam == "skill":
        print("You stick your cartwheel!")
    if beam == "routines" or beam == "routine":
        print("You did such a good routine, that you got a standing ovation!")
    else:
        print("I'm sorry, that wasn't one of your options.")
else:
    print("I'm so sorry, that did not get proccesed correctly, please pick Vault, Bars, Beam, or Floor! :)")