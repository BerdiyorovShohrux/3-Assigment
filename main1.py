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



