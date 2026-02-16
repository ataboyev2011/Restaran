# while True:
#     weeks = {
#         "1":"Dushanba",
#         "2":"Seshanba",
#         "3":"Chorshanba",
#         "4":"Payshanba",
#         "5":"Juma",
#         "6":"Shanba",
#         "7":"Yakshanba"
#     }
# kun_raqami = input("KUn raqamini kiriting ?")
# hafta_kuni = weeks.get(kun_raqami,"Boshqa hafta kunini kiritdingiz")
# print(hafta_kuni)
# play_again = input("Yana bir marta urinish (ha/yo'q)?")
# if play_again == "no":




# class Oyinchoq:
#     def __init__(self, nomi, material): 
#         self.nomi = nomi
#         self.material = material

#     def get_material(self):
#         return 'Oyinchoq materiali nomalum'

#     def info(self):
#         return self.get_material()
    
# class Robot(Oyinchoq):
#     def __init__(self, nomi, material):
#         super().__init__(nomi, material)

#     def get_material(self):
#         return f'{self.nomi} bu robot oyinchoq va u asosan {self.material}dan ishlab chiqariladi.' 
    

# class Qogirchoq(Oyinchoq):
#     def __init__(self, nomi, material):
#         super().__init__(nomi, material)

#     def get_material(self):
#         return f'{self.nomi} bu qogirchoq va u asosan {self.material}dan ishlab chiqariladi.'
    

# oyinchoqlar = [
#     Robot('Buzz', 'plastik'),
#     Qogirchoq('Barbie', 'paxta')
# ]

# for i in oyinchoqlar:
#     print(i.info())


















# TG BOT






# from telegram import Update
# from telegram.ext import (
#     ApplicationBuilder,
#     CommandHandler,
#     MessageHandler,
#     ConversationHandler,
#     ContextTypes,
#     filters
# )

# ASK_NAME = 1

# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text('Assalomu Aleykun, ismingizni kiriting')
#     return ASK_NAME

# async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     name = update.message.text
#     context.user_data['name'] = name

#     await update.message.reply_text(
#         f'Xush kelibsiz, {name}!'
#     )
#     return ConversationHandler.END

# conv_handler = ConversationHandler(
#     entry_points=[CommandHandler('start' , start)],
#     states={
#         ASK_NAME: [MessageHandler(filter.TEXT & filters.COMMAND, get_name)]
#     },
#     fallbacks=[]
# )




# app = ApplicationBuilder().token(TOKEN).build()
# app.add_handler(conv_handler)

# print('Bot ishga tushdi')
# app.run_polling()



# import random

# class Kasalxona:
#     def __init__(self):
#         self.shifokorlar = {
#             "Aliyev": random.randint(1, 11),
#             "Karimova": random.randint(1, 11),
#             "Usmonov": random.randint(1, 11)
#         }

#     def navbat_olish(self):
#         shifokor = random.choice(list(self.shifokorlar.keys()))
#         odam_soni = self.shifokorlar[shifokor]
#         bilet = random.randint(1, 50)

#         print(f"Sizning navbatingiz: {bilet}")
#         print(f"Shifokor: {shifokor}")
#         print(f"Bu shifokorda {odam_soni} ta odam bor")

#     def shifokorlar_royxati(self):
#         for ism, soni in self.shifokorlar.items():
#             print(f"{ism} — {soni} ta odam")

# kasalxona = Kasalxona()

# kasalxona.shifokorlar_royxati()
# print("------")
# kasalxona.navbat_olish()




# class Doktor:
#     def __init__(self,name):
#         self.name = name
#         self.bemorlar = []

#     def add_bemor(self,bemor_name):
#         self.bemorlar.append(bemor_name)

#     def show_bemor(self):
#         return self.bemorlar
    
#     def count_bemor(self):
#         return len(self.bemorlar)
    

# class Shifaxona:
#     def __init__(self,name):
#         self.name = name
#         self.doktrlar = []

#     def add_doktr(self,doc_name):
#         self.doktrlar.append(doc_name)

#     def show_doktors(self):
#         for index , ism in enumerate(self.doktrlar):
#             print(f"{index}.{ism}")


# class Bemor:
#     def __init__(self,name):
#         self.name = name
#     def choose_doktor(self,doktr):
#         doktr.add_bemor(self.name)
#         print(f"{self.name} {doktr.name} ga navbatga yozildingiz")
#         print(f"Navbatda : {doktr.count_bemor()} va ular {doktr.show_bemor()}")
# bemor1 = Bemor("Ali")
# bemor2 = Bemor("Ixlos")
# bemor3 = Bemor("Abduvayid")
# bemor4 = Bemor("Salimbek")
# bemor5 = Bemor("Jamshid")
# bemor6 = Bemor("Abdumajid")
# dokktr1 = Doktor("Dr. Xumoyun")
# dokktr2 = Doktor("Dr. Fozilbek")
# shifaxona1 = Shifaxona("Shifoxona 1")

# shifaxona1.add_doktr(dokktr1)

# bemor1.choose_doktor(dokktr1)
# bemor2.choose_doktor(dokktr1)










# class Avtomobil:
#     def __init__(self , avto_nomi , avto_narx):
#         self.avto_nomi = avto_nomi
#         self.avto_narx = avto_narx
#         self.mijozlar = []

#     def add_mijoz(self , mijoz_name):
#         self.mijozlar.append(mijoz_name)

#     def narx_hisobla(self):
#         return self.avto_narx / 2

#     def mijozlarni_korsatish(self):
#         return self.mijozlar

#     def navbat_mijozlar(self):
#         return len(self.mijozlar)


# class Avtosalon:
#     def __init__(self , salon_name):
#         self.salon_name = salon_name
#         self.avtolar = []

#     def add_avtomobil(self , avto):
#         self.avtolar.append(avto)

#     def avtolarni_korsatish(self): 
#         for joylashuv , model in enumerate(self.avtolar, start=1):
#             print(f'{joylashuv}. {model.avto_nomi}')


# class Haridor:
#     def __init__(self, mijoz_ism):
#         self.mijoz_ism = mijoz_ism

#     def avto_tanlash(self , mashina):
#         mashina.add_mijoz(self.mijoz_ism)
#         print(f'{self.mijoz_ism} {mashina.avto_nomi} ga boshlangich tolov {mashina.narx_hisobla()} so\'m tolab navbatga yozildi')
#         print(f'Navbatda: {mashina.navbat_mijozlar()} nafar haridor bor.')


# haridor1 = Haridor('Xumoyun')
# haridor2 = Haridor('Jamshid')

# avto1 = Avtomobil('Jentra' , 160000000)
# avto2 = Avtomobil('Cobalt' , 150000000)

# avtosalon1 = Avtosalon('Pitnak bozor')
# avtosalon1.add_avtomobil(avto1)
# avtosalon1.add_avtomobil(avto2)

# haridor1.avto_tanlash(avto1)
# haridor2.avto_tanlash(avto1)


        
        
    
# class Ovqat:
#     def __init__(self, ovqat_nomi, ovqat_narxi):
#         self.ovqat_nomi = ovqat_nomi
#         self.ovqat_narxi = ovqat_narxi
#         self.mijozlar = []

#     def add_mijoz(self, mijoz_ismi):
#         self.mijozlar.append(mijoz_ismi)

#     def get_price(self, soni):
#         return self.ovqat_narxi * soni


# class Restoran:
#     def __init__(self, restoran_nomi):
#         self.restoran_nomi = restoran_nomi
#         self.ovqatlar = []

#     def add_food(self, food):
#         self.ovqatlar.append(food)

#     def menyu(self):
#         for ovqat in self.ovqatlar:
#             print(f"{ovqat.ovqat_nomi} - {ovqat.ovqat_narxi} so'm")


# class Mijoz:
#     def __init__(self, klient_name):
#         self.klient_name = klient_name

#     def ovqat_tanlash(self, food, soni):
#         food.add_mijoz(self.klient_name)
#         print(f"{self.klient_name} {soni} ta {food.ovqat_nomi} buyurtma qildi")
#         print(f"Jami: {food.get_price(soni)} so'm\n")

# mijoz1 = Mijoz('Ali')
# ovqat1 = Ovqat('Shashlik', 16000)
# ovqat2 = Ovqat('Suv', 15000)
# ovqat3 = Ovqat('Salad', 55000)
# ovqat4 = Ovqat('Somsa', 50000)
# restoran1 = Restoran('Sardor Restoran')
# restoran1.add_food(ovqat1)
# restoran1.add_food(ovqat2)
# restoran1.add_food(ovqat3)
# restoran1.add_food(ovqat4)
# restoran1.menyu()
# print()
# mijoz1.ovqat_tanlash(ovqat1, 4)
# mijoz1.ovqat_tanlash(ovqat2, 2)
# mijoz1.ovqat_tanlash(ovqat3, 2)
# mijoz1.ovqat_tanlash(ovqat4, 1)


 
    
    
    
    
    
    
    















































































































































































































































































































































































































































































1










