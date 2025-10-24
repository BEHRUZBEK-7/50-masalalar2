# 1
# a = float(input("Ballni kiriting: "))
# if 0 < a >100 :
#     print("ballni hato kiritinngiz")
# else:
#     try:
#         if 90 <= a <= 100:
#             print("A ")
#         elif 80 <= a <=89:
#             print("B")
#         elif 70 <= a <= 79:
#             print("C")
#         elif 60 <= a <= 69:
#             print("D")
#         else:
#             print("F")
#     except:
#         print("Qiymatda hatolik")
# 2
# y = int(input("yoshingizni kiriting:"))
# d = int(input("daromatni kiriting: "))
# if y < 0 or y > 120 or d < 0 :
#     print("Xato: Yosh 0-120 oralig‘ida, daromad musbat bo‘lishi kerak.")
# else:
#     try:
#         if y <= 18:
#             print("soliq 0 %")
#         elif y <= 60 :
#             if d > 5000:
#                 print("soliq 20%")
#             else:
#                 print("soliq 10%")
#         else:
#             print("soliq 5%")
#     except:
#         print("kiymatda hatolik")
# 3
# # Kirish: hafta kunini va soatni so‘rash
# kun = int(input("Hafta kunini kiriting (1–7): "))
# soat = int(input("Soatni kiriting (0–23): "))

# # Kirish chegaralarini tekshirish
# if kun < 1 or kun > 7 or soat < 0 or soat > 23:
#     print("Xato: Kun 1‑7, soat 0‑23 oralig‘ida bo‘lishi kerak.")
# else:
#     # Dam olish kunlari (shanba = 6, yakshanba = 7)
#     if kun == 6 or kun == 7:
#         print("Dam olish kuni")
#     else:
#         # Ish kunlari
#         if 9 <= soat <= 17:
#             print("Ish vaqti")
#         else:
# #             print("Ish vaqtidan tashqari")
# #4
# h = float(input("Havo haroratini kiriting: "))
# y_h = input("yomgir holatini kiriting: ").lower
# if h < -50 or h > 60 :
#     print("hata maliumat kiritingiz")
# else:
#     if h < 0:
#         print("qor yogishi mumkin")
#     elif h <= 20:
#         if y_h == "true"
#             print("yomgir yogishi mumkin va sovuq")
#         else:
#             print("yomgir yogishi mumkin")
#     elif h <= 40:
#         if y_h == "true":
#             print("yomgir yogishi mumkin va iliq")
#         else:
#             print("yomgir yogishi mumkin")
#     else:
#         if y_h == "true":
#             print("yomgir yogishi mumkin va issiq")
#         else:
#             print("yomgir yogishi mumkin")
# 5
# a = int(input("Masofani kiriting (km): "))
# b = int(input("Vaqtni kiriting (soat): "))
# if b <= 0:
#     print("Xato: Vaqt nol yoki manfiy bo'lishi mumkin emas.")
# if a < 0:
#     print("Xato: Masofa manfiy bo'lishi mumkin emas.")
# else:
#    try:
#        if a < 5  :
#            print("Piyoda")
#        elif 5 < a < 50 :
#            if b < 1:
#                 print("atobusda")
#            else:
#                 print("velosipedda")
#        elif a > 50:
#                print("samolyotda")
#    except:
#        print("Xato: Noto'g'ri qiymat kiritildi.")
# 6
# y = int(input("yoshingizni kiriting: "))
# m = int(input("oylik daromadingizni kiriting: "))
# if y < 0 or y > 120 or m < 0 :
#     print("Xato: Yosh 0-120 oralig‘ida, daromad musbat bo‘lishi kerak.")
# else:
#     try:
#         if y < 18:
#             print("soliq 0 %")
#         elif 18 <= y <= 60 :
#             if m > 7000:
#                 print("soliq 25%")
#             else:
#                 print("soliq 15%")
#         else:
#             print("soliq 10%")
#     except:
#         print("kiymatda hatolik")
# 7
# o = int(input("ovqat turini kiriting (go'sht, sabzavot, baliq): "))
# n = int(input("narhni kiriting: "))
# if n < 0 :
#     print("Xato: Narh musbat bo‘lishi kerak.")
# else:
#     try:
#         if o == "go'sht":
#             if n > 50:
#                 print("premum go'shtli taom")
#             else:
#                 print("oddiy go'shtli taom")
#         elif o == "sabzavot":
#             if n > 30:
#                 print("premum sabzavotli taom")
#             else:
#                 print("oddiy sabzavotli taom")
#         elif o == "baliq":
#             if n > 40:
#                 print("premum baliq taom")
#             else:
#                 print("oddiy baliq taom")
#     except:
#         print("kiymatda hatolik")
#
# 8
# b = float(input("bahoni kiriting: "))
# c = float(input("daromadni kiriting: "))
# if b < 0 or c < 0:
#     print("Xato: Baho va daromad musbat bo‘lishi kerak.")
# else:
#     try:
#        if b < 0.3:
#            print("stipendiya berilmaydi")
#        elif b < 0.4:
#            if c < 1000:
#                print("oddiy stipendiya")
#            else:
#                print("stipendiya berilmaydi")
#        elif b >= 0.5:
#            if c < 2000:
#                print("yuqori stipendiya")
#            else:
#                print("stipendiya berilmaydi")
#     except:
#        print("kiymatda hatolik")
# 9
# d = int(input("daqiqani kiriting: "))
# i = int(input("internet ma'lumotlarini kiriting (MB): "))
# if d < 0 or i < 0:
#     print("Xato: Daqiqa va internet ma'lumotlari musbat bo‘lishi kerak.")
# else:
#     try:
#         if d  < 100:
#             print("mini tarif")
#         elif d  < 500:
#             if i < 5000:
#                 print("standart tarif")
#             else:
#                 print("asosiy tarif")
#         elif d  >= 500:
#             print("premium tarif")
#     except:
#         print("kiymatda hatolik")
# 10
# h = int(input("haroratni kiriting (Celsius): "))
# s = int(input("shamol tezligini kiriting (km/soat): "))
# if h < -50 or h > 60 or s < 0:
#     print("Xato: Harorat -50 dan 60 gacha, shamol tezligi musbat bo‘lishi kerak.")
# else:
#     try:
#         if h < 10 and s > 10:
#             print("uyda qolish tavsiya etiladi")
#         elif h <= 25:
#             if s <= 10:
#                 print("yurish uchun qulay")
#             else:
#                 print("yurish uchun sharoit yaxshi emas")
#         else:
#             if s <= 10:
#                 print("issiq ob-havo")
#             else:
#                 print("issiq ob-havo, lekin shamol bor")
#     except:
#         print("kiymatda hatolik")
# 11
