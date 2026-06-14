contacts = {
       "alex":57777483,
       "sam":67774893,
       "ron":88694030,
       "lia":86594033,
       "aliza":45023048,
       "max":50483933
}

phone_number = set(contacts.values())

while True:
    print("1. Add contacts ")
    print("2. search contacts")
    print("3.update contacts")
    print("4.delete contact")
    


    choice  = int(input("Enter your choice (1-4):"))   

    if choice == 1:
        name = input("Enter a name  :")
        number = int(input("Enter the phone number:"))
        if number in phone_number:
            print("already saved ")
        else:
            contacts[name] = number
            phone_number.add(number)
            print("add successfully")   

    elif choice == 2:
        name = input("Enter name :")
        if name in contacts:
            print("name:",name )
            print("number:" , contacts[name])
        else:
            print("contact not found")    
    elif choice == 3:
        name = input("Enter the name to update:")  
        if name in contacts:
            new_number = int(input("Enter the new number:"))     
            if new_number in phone_number:
                print("already exist!") 
            else:
                old_number = contacts[name]
                phone_number.remove(old_number)
                contacts[name] = new_number
                phone_number.add(new_number)    
                print("update successfully")

        else:
            print("contact not found")
        
    elif choice == 4:
        name = input("Enter name to delete:")
        if name in contacts:
            phone_number.remove(name)
            del contacts[name]
            print("name delete successfully")
        else:
            print("contact not found")    
    else:
      print("please choose number between (1-4)")            
         