#Listegi takirarlangan sandi tabiw
sanlar = [1,2,3,3,4,5]
for a in sanlar:
    if sanlar.count(a) > 1:
        print(f"{a} sani takirarlangan")
        break