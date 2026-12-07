import random

rand_start = 1
rand_end = 100

while True:
    sir = random.randint(rand_start, rand_end)
    urinish = 0
    
    while urinish < 7:
        taxmin = int(input("Taxmin: "))
        urinish += 1
        if taxmin == sir:
            print(f"Topdingiz! {urinish} urinishda")
            break
        elif taxmin < sir:
            print("Kattaroq")
        else:
            print("Kichikroq")
    
    if taxmin != sir:
        print("Yutqazdingiz. Son:", sir)
    
    is_game = input("Yana uynaysizmi? (ha/yoq): ")

    if is_game == "ha":
        print("davom etamiz !!!")
        
        diff = int(input("1. 1- 10\n2. 1-100\n3. 1-1000\n"))
        if diff == 1:
            rand_end = 10
        elif diff == 2:
            rand_end = 100
        elif diff == 3:
            rand_end = 1000

    elif is_game == "yoq":
        print("salomat bo'ling !")
        break
    else :
        print("salomat bo'ling !")
        break
