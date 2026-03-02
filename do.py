while True:
    num = int(input("enter the number: "))
    if num == 2:
        print ("neen gedde kano manguntulle ")
    else:
        print ("neen soothe kano manguntulle ")
    
    choice = input("Do you want to continue? (yes/no): ")
    if choice.lower() != "yes":
        break 