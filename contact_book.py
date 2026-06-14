


contacts={}

print("------------- CONTACT BOOK---------")


while True:
    print(" \n  CONTACT BOOK")


    print("1.Add contact")
    print("2. view all contacts")
    print("3.Search contact")
    print("4.Dlete contact")
    print("5.Exit")
    
    choice=input("write your choice :")

    if choice=="1"   :
        name=input("Your conatact name  :")
        number=input("write your number  :")
        contacts[name]=number
        print("Your contact" , name ,":" ,number,"succesfully added")


    elif choice=="2"   :
        if not contacts:
            print("no contacts here yet")
   
        else:
            print("     Here are your contacts : ")
            for name , number in contacts.items():
                print(      name ,":" , number)
    
    elif choice=="3"   :
        print("FIND YOUR CONTACT")
        user=input("Write you contact name  : ")
        if user in contacts:
            print(user , "contactr number is " , contacts[user])
        else:
            print("contact not found")

    elif choice=="4":
        dlet=input("write your contact name  :")
        if dlet in contacts:
            del contacts[dlet]
            print(dlet , "contact is dleted successfully")
        else:
            print("contact not found")
    
    elif choice=="5":
        print("Your exited successfully")
        break

    else:
        print("invaalid input")

