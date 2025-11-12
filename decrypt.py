while True:
    print()
    print("Welcome S3XY".center(50, "-"))
    print("\t1) 3ncrypt")
    print("\t2) D3crypt")
    print("\t0) 3xit")
    print("-"*50)
    
    choice = input("What do you w4nt? ")
    if int(choice) == 1:
        plain_text = input("Enter your text: ")
        encrypted = ""
        for c in plain_text:
            c = (ord(c)+2) * 5
            encrypted+=chr(c)
        print("Encrypted to:", encrypted)
        
    elif int(choice) == 2:
        encrypted_text = input("Enter your text: ")
        decrypted = ""
        for c in encrypted_text:
            c = (ord(c)//5) - 2
            decrypted+=chr(c)
        print("Decrypted to:", decrypted)

    elif int(choice) == 0:
        print("Have a nice D4%&!".center(50, "-"))
        break
    else:
        print("\n" + "!"*17)
        print(f"{{{choice}}} is invalid #@$!")