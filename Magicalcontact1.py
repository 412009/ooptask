from Magicalcontact import *
name=input("enter your name\n")
phoneno=input("enter your phone number\n")
Email=input("enter your email\n")

try:
    INFO=Magicalcontact(name,Email,phoneno)
    modifying=input("enter 1 to modify the Email, 2 to modify the phone number or press enter to skip")
    if modifying=="1":
        newemail=input("enter the new email : ")
        INFO.set_email(newemail)
    elif modifying=="2":
        newphoneno=input("enter the new phone number : ")
        INFO.set_phoneno()
    INFO.get_name()
    INFO.getphone_no()
    INFO.getemail()
    INFO.describe()
    house=input("enter the house you are in ").capitalize()
    gender=input("Are youu a girl or a boy ").lower()
    core=input("enter the core of your wand ")
    wood=input("enter the wood of your wand ")
    length=input("enter the lenght of your wand ")
    
    if gender=="boy":
        Worwgender="wizard"
    else:
        WorWgender="witch"
    WorW=witchorwizard(name,Email,phoneno,house,WorWgender,core,wood,length)
        
    WorW.getwand()
    WorW.gethouse()
    WorW.describe()
    species=input("enter the species of the creature ")
    istame_input=input("enter wether it is tamed or not if yes print(True) if not print(False)")
    if istame_input=="True":
        istame=True
    else:
        istame=False
    if istame:
        CRistame="tame"
    else:
        CRistame="not tame"
        
    creature=MagicalCreature(name,Email,phoneno,species,CRistame)
    
    creature.get_species()
    creature.istame()
    creature.describe()
    MGB=MagicalContactBook()
    MGB.add(INFO)
    MGB.add(WorW)
    MGB.add(creature)
    MGB.showing()
    searched=input("enter rhe class you want to search for if you don't want just press enter to skip ")
    if searched:
        MGB.search(searched)
except ValueError as e:
     print(e)
