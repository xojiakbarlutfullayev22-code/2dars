a = int(input("A tomonini kiriting: "))
b = int(input("B tomonini kiriting: "))
c = int(input("C tomonini kiriting: "))

if a > 0 and b > 0 and c > 0 and a < (b+c) and b < (a+c) and c < (a+b):
    print("Uchburchak mavjud")
else:
    print("Uchburchak mavjud emas")