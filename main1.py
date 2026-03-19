ism = input("Ismingizni kiriting: ")
yosh = input("Yoshingizni kiriting: ")
manzil = input("Manzilingizni kiriting: ")
tel = input("Telefon raqamingizni kiriting: ")

if not (ism and yosh and manzil and tel):
    print("Ma'lumot to'liq emas!")
else:
    yosh = int(yosh)
    if yosh < 18:
        print("Sizga bu tizimdan foydalanish cheklangan.")
    else:
        profil = {"ism": ism, "yosh": yosh, "manzil": manzil, "tel": tel}
        print("Profil yaratildi:", profil)







people = {}
for i in range(3):
    name = input("Ism kiriting: ")
    age = int(input("Yosh kiriting: "))
    people[name] = age
odamlar = sorted(people.items(), key=lambda x: x[1])
print("Yosh bo'yicha tartib:")
for name, age in odamlar:
    print(name, age)





#AI

n = int(input("Nechigacha Fibonacci chiqarilsin: "))
a = 0
b = 1
while a <= n:
    print(a)
    a, b = b, a + b





email = input("Email kiriting: ")
if "@" not in email:
    print("Noto'g'ri elektron pochta manzili")
elif email.endswith("@gmail.com"):
    print("Siz Gmail foydalanuvchisiz")
elif email.endswith("@yahoo.com"):
    print("Siz Yahoo foydalanuvchisiz")
elif email.endswith("@outlook.com"):
    print("Siz Outlook foydalanuvchisiz")
else:
    print("Email aniqlanmadi")






print("4. XARIDLAR")
products = {}
for i in range(3):
    name = input("Mahsulot nomi: ")
    price = float(input("Narxi: "))
    if price > 100000:
        price *= 0.9
    products[name] = price

total = sum(products.values())
print("Jami:", total)




students = {}
for i in range(3):
    name = input("Talaba ismi: ")
    grade = int(input("Baho: "))
    students[name] = grade
for name, grade in students.items():
    if grade > 90:
        natija = "A'lo baho"
    elif grade > 80:
        natija = "Yaxshi baho"
    elif grade > 70:
        natija = "Qoniqarli"
    else:
        natija = "Yomon baho"
    print(name, "-", natija)




print("takrorlanmas sonlar")
list = []
for i in range(10):
    list.append(int(input("Son: ")))

sonlar = list(set(list))
print("Takrorlanmas:", sonlar)





print("Juft va toqsonni filtrlash")
juft = []
toq = []

for i in range(10):
    n = int(input("Son: "))
    if n < 0:
        continue
    if n % 2 == 0:
        juft.append(n)
    else:
        toq.append(n)

print("Juft:", juft)
print("Toq:", toq)







til = input("Biladigan tillar: ").split(",")
if "Python" in til:
    print("Siz Python dasturchisiz")
elif "JavaScript" in til:
    print("Siz web dasturchisiz")
else:
    print("Siz dasturchi emassiz")







print("Chegirma mevalarga")
products = {
    "olma": 200000,
    "banan": 400000,
    "uzum": 500000
}
total = sum(products.values())

if total > 1000000:
    total *= 0.9
elif total > 500000:
    total *= 0.95

print("Jami:", total)







nums = []
for i in range(10):
    nums.append(int(input("Son: ")))
ha = []
yoq = []

for n in nums:
    if nums.count(n) > 1:
        if n not in ha:
            ha.append(n)
    else:
        yoq.append(n)
print("Takror:", ha)
print("Takrorlanmagan:", yoq)


















jami = 0
for i in range(3):
    narx = int(input(f"{i+1}-mahsulot narxini kiriting: "))
    jami += narx
print("Jami narx:", jami)
if jami > 1000000:
    chegirma = 10
    yangi = jami - (jami * chegirma / 100)
    print(f"{chegirma}% chegirma qo‘llandi")
elif jami > 500000:
    chegirma = 5
    yangi = jami - (jami * chegirma / 100)
    print(f"{chegirma}% chegirma qo‘llandi")
else:
    yangi = jami
    print("Chegirma yo‘q")
print("Chegirmadan keyin:", yangi)

