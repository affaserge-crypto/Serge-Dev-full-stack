age=int(input("Entrer votre age svp : "))
nationalité=input("Entrer votre nationalité svp : ").upper()
if age>=18:
    if nationalité=="BÉNINOIS":
        print("Vous pouvez voter")
    else:
        print("Aller voter au",nationalité)
else:
    print("Vous etrê encore mineur")
