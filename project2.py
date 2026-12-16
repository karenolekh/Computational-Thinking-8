a = input("Do you have a competition or practice today?")
if a == "practice" or a == "Practice":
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
        elif beam == "routines" or beam == "routine":
            print("You did such a good routine, that you got a standing ovation!")
        else:
            print("I'm sorry, that wasn't one of your options.")
    elif gym == "tumble track" or gym == "Trampoline" or gym == "Tumble Track" or gym == "trampoline" or gym == "TRAMPOLINE" or gym == "TUMBLE TRACK":
        tramp = input("Do you want to play copycat or add-on?")
        if tramp == "Add-on" or tramp == "add-on":
            print("You win the game!")
        elif tramp == "copycat" or tramp == "Copycat":
            print("You win the game!")
        else:
                print("I'm sorry, that wasn't one of your options.")
    else:
        print("I'm so sorry, that did not get proccesed correctly, please pick Trampoline, Vault, Bars, Beam, or Floor! :)")
elif a == "Competition" or a == "competition":
    comp = input("Where is your competition?")
    if comp == "idk" or comp == "I don't know":
         print("Well, that's not good!")
    else:
        print(f"OMG, I love {comp}!")
    ev = input("What event do you start on?")
    if ev == "Floor" or ev == "floor":
        print("You get a 10 and a standing ovation!")
        print("You place first on every event and all around!")
    elif ev == "Bars" or ev == "bars":
        print("You get a 10 and a standing ovation!")
        print("You place first on every event and all around!")
    elif ev == "Vault" or ev == "vault":
        print("You get a 10 and a standing ovation!")
        print("You place first on every event and all around!")
    elif ev == "Beam" or ev == "beam":
        print("You get a 10 and a standing ovation!")
        print("You place first on every event and all around!")
    else:
        print("I'm sorry, that wasn't one of your options, please choose vault, bars, beam, or floor.")
else:
    print("I'm sorry, that wasn't one of your options, please choose competition or practice.")