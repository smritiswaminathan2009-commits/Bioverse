import random
print("Biotech Startup Simulator")
startup_name=input("Enter the name of your startup")
print("Welcome to",startup_name)

print("\n---------------------------")
money=1000000
research=0
investor_confidence=50
quarter=1

while True:
    print("\n------------------------------")
    print("Money $ available:",money)
    print("Research :",research)
    print("investor_confidence:",investor_confidence)
    print("Quarter:",quarter)

    print("To start building , Choose an option:")
    print("1.Hire scientists")
    print("2.Run Experiments")
    print("3.Pitch to investors")
    print("4.Request for funding")
    print("5.View company status")
    print("6.End quarter")
    print("7.Exit game")

    choice=input("Enter a choice")
    if choice == "1":
    
        money_spent=random.randint(50000,100000)
        money-=money_spent
        research_gain=random.randint(5,15)
        research+=research_gain
        print("You hired scientists")
        print("research:",research)
    elif choice == "2":
        money_spent=random.randint(70000,120000)
        money-=money_spent
        research_gain=random.randint(10,25)
        research+=research_gain
        print("Experiments completed")
        print("research:",research_gain)
    elif choice == "3":
        if research>=30:
            investor_confidence+=10
            print("Investors were impressed")
        else:
            investor_confidence-=5 
            print("Investors were not impressed")
    elif choice == "4":
        if investor_confidence>=60:
            money_gained=random.randint(500000,700000)
            money+=money_gained
            print("Funding secured")
        else:
            print("Funding Rejected")
    elif choice == "5":
        print("\n------COMPANY STATUS-------")
        print("Money $ available:",money)
        print("Research :",research)
        print("investor_confidence:",investor_confidence)
        print("Quarter:",quarter) 
    elif choice == "6":
        quarter+=1
        print("quarter ended")
    elif choice == "7":
        print("Thankyou for playing ,goodbye")
        break

    else:
        print("invalid choice")
       
    
    if research >= 100:
        print("\nCongratulations!")
        print("Your company successfully developed a new therapy.")
        break

    if money <= 0:
        print("\nCompany bankrupt.")
        break

    if investor_confidence <= 0:
        print("\nInvestors lost confidence.")
        break                                
