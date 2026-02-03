# class Mahsulot:
#     def __init__(self,mahsulot_nomi , mahsulot_narxi , mahsulot_turi):
#         self.name = mahsulot_nomi
#         self.price = mahsulot_narxi
#         self.turi = mahsulot_turi

#     def get_info(self):
#         return f"Mahsulot nomi : {self.name}\nMahsulot narxi : {self.price}\nMahsulot turi" 

# class Sut_Mahsulotlari(Mahsulot):
#     def__init__(self,mahsulot_nomi, mahsulot_narxi, mahsulot_turi, litr):
#        super().__init__(mahsulot_nomi, mahsulot_narxi, mahsulot_turi)
#        self.litr = litr

#     def get_info_sut(self):
#         return f"{self.get_info()}mahsulotidan do'konda {self.litr} litr bor"

# class Shakar(Mahsulotlar):
#     def __init__(self, mahsulot_nomi, mahsulot_narxi, mahsulot_turi, kg):
#         super().__init__(mahsulot_nomi, mahsulot_narxi, mahsulot_turi)
#         self.kg = kg

#     def get_data(self):
#         return f"{self.set_info()} {self.kg} klogramm bor"




# 1
# class Avto:
#     def __init__(self, model, rang , yurgan , yil, uzatma ):
#         self.model = modeli
#         self.rang = rangi
#         self.yurgani = yurgani 
#         self.yil = yili
#         self.uzatma = uzatma

#     def get_info(self):
#         return f"{self.model} mashina haqida ma'lumotlar"
# class Mersedes(Avto):
#     def __init__(self, model, rang, yurgan, yil, uzatma,class_turi, salon, amg):
#         super().__init__(madel, rang, yurgan, yil, uzatma)
#         self.class_turi = class_turi
#         self.salon = salon
#         self.amg = amg
#     def sport_rejimi(self):
#         if self.amg:
#             return "AMG Turbo rejim yoqildi"
#         else:
#             return "Bu Mers AMG emas" 


# 2
# class Ota:
#     def __init__(self, ism, yosh):
#         self.ism = ismi
#         self.yosh = yoshi

#     def get_info(self):
#         return f"{self.ism} ismi: yoshi:"

# class Bola(Ota):
#     def __init__(self, ism, yosh, maktab_nomi):
#         super().__init__(ism, yosh)
#         self.school = maktab_nomi
#     def get_data(self):
#         return f"{self.get_info()}\nMaktab nomi: {self.school}"
# bola = Bola("Sevinch",13,"6-maktab")         


# 3
# class Hayvon:
#     def __init__(self,nomi,jinsi,rangi):
#         self.nomi = nomi
#         self.jinsi = jinsi
#         self.rangi = rangi
#     def get_info(self):
#         return f"Nomi: {self.nomi}\nJinsi: {self.jinsi}\nRangi: {self.rangi}"
# class It(Hayvon):
#     def __init__(self, nomi, jinsi, rangi,turi,urug):
#         super().__init__(nomi, jinsi, rangi)
#         self.turi = turi
#         self.urug = urug
#     def get_data(self):
#         return f"{self.get_info()}\nTuri: {self.turi}\nUrug'i: {self}"
# class Mushuk(Hayvon):
#     def __init__(self, nomi, jinsi, rangi, turi):
#         super().__init__(nomi, jinsi, rangi)
#         self.turi = turi
#     def get_data(self):
#         return f"Turi: {self.turi}" 



# 4
# class Avto:
#     def __init__(self,madel,yil,rang,dvigatel,yoqilgi,uzatma):
#         self.madel = madel
#         self.yil = yil
#         self.rang = rang
#         self.dvigatel = dvigatel
#         self.yoqilgi = yoqilgi
#         self.uzatma =uzatma
#     def get_info(self):
#         return f"{self.madel} mashinasi haqida ma'lumotlar:\n"
# class Avtomobil(Avto):
#     def __init__(self, madel, yil, rang, dvigatel, yoqilgi, uzatma):
#         super().__init__(madel, yil, rang, dvigatel, yoqilgi, uzatma)
#     def get_info(self):
#         return f"{self.get_info()}Yili: {self.yil}\nRang: {self.rang}\nDvigatel: {self.dvigatel}\nYoqilgi: {self.yoqilgi}\nUzatma: {self.uzatma}"


# 5
# class Talaba:
#     def __init__(self,yoshi,ismi):
#         self.yoshi = yoshi
#         self.ismi = ismi
#     def get_info(self):
#         return f"Ismi: {self.ismi}\nYoshi: {self.yoshi}"
# class Bakalavr(Talaba):
#     def __init__(self, yoshi, ismi,maktab_baholari):
#         super().__init__(yoshi, ismi)
#         self.baho = maktab_baholari
#     def get_data(self):
#         return f"{self.get_info()}\nMaktab baholari: {self.baho}"
# class Magistr(Talaba):
#     def __init__(self, yoshi, ismi,bakalavr_bahosi):
#         super().__init__(yoshi, ismi)
#         self.bakalavr = bakalavr_bahosi
#     def get_data(self):
#         return f"{self.get_info()}\n Bakalavr bahosi: {self.bakalavr}"


# 6
# class Ustoz:
#     def __init__(self,ismi,yoshi,fani):
#         self.ismi = ismi
#         self.yoshi = yoshi
#         self.fan = fani
#     def get_info(self):
#         return f"Ismi: {self.ismi}\nYoshi: {self.yoshi}\nDars beradigan fani: {self.fan}"
# class InformatikaUstozi(Ustoz):
#     def __init__(self, ismi, yoshi, fani, dasturlash_tili,project):
#         super().__init__(ismi, yoshi, fani)
#         self.til = dasturlash_tili
#         self.project = project
#     def get_data(self):
#         return f"{self.get_info()}\nBiladigan dasturlsh tillari: {self.til}\nIshtirok etgan va amalga oshirgan loyihalari: {self.project}"



# 7
# class Tech:
#      def __init__(self, rangi, model):
#          self.rang = rangi
#          self.model = model
#      def get_tech(self):
#          return f"Modeli: {self.model}\nRangi: {self.rang}"
# class Kompyuter(Tech):
#      def __init__(self, model, rangi,xotirasi,ram):
#          super().__init__(model, rangi)
#          self.memory = xotirasi
#          self.ram = ram
#      def kompyuter_data(self):
#          return f"{self.get_info()}\nXotirasi: {self.memory}\nRAMi: {self.ram}"


# 8
# class Kompyuter:
#     def __init__(self, nomi, ekran ):
#         self.name = nomi
#         self.screen = ekran

#     def info(self):
#         return f"Kompyuter nomi {self.name}\nKompyuter ekrani o'lchami:{self.screen}"

# class Noutbook(Kompyuter):
#     def __init__(self, nomi, ekran, shlef, touchbat, akkumlyator):
#         super().__init__(nomi, ekran)
#         self.shelf = shelf 
#         self.touchbat = touchbat
#         self.batareya = akkumlyator

#     def get_info(self):
#         return f"{self.info()}\nNoutbook ochilish gradusi {self.shlef}\nTouchbat borligi :{self.touch}\nZaryadkasi :{self.batareya}"


# hp = Noutbook("Hp Envy" , "15.6 dyumm" , "180^gradus" , "Bor" , "aktiv holatda 5 soatga yetadi")

# print(hp.get_info())  



# 9
# class Shaxs:
#     def __init__(self,ismi,yoshi,birth_day):
#         self.ismi = ismi
#         self.yoshi = yoshi
#         self.birthday = birth_day
#     def shaxs_info(self):
#         return f"Ismi: {self.ismi}\nYoshi: {self.yoshi}\nTug'ilgan kuni: {self.birthday}"
# class Oqituvchi(Shaxs):
#     def __init__(self, ismi, yoshi, birth_day,fani):
#         super().__init__(ismi, yoshi, birth_day)
#         self.fan = fani
#     def get_teacher(self):
#         return f"{self.get_info()}\nDars beradigan fani: {self.fan}"


# 10
# class Mashina:
#     def __init__(self,model,rang,uzatma,yoqilgi,dvigatel,yil):
#         self.model = model
#         self.rang = rang
#         self.uzatma = uzatma
#         self.yoqilgi = yoqilgi
#         self.dvigatel = dvigatel
#         self.yil = yil
#     def get_car(self):
#         return f"Modeli: {self.model}\nRangi: {self.rang}\nYili: {self.yil}\nDvigateli: {self.dvigatel}\nYoqilgisi: {self.yoqilgi}\nUzatma: {self.uzatma}"
# class YukMashina(Mashina):
#     def __init__(self, model, rang, uzatma, yoqilgi, dvigatel, yil,tonna):
#         super().__init__(model, rang, uzatma, yoqilgi, dvigatel, yil,)
#         self.tonna = tonna
#     def yukmashina_info(self):
#         return f"{self.get_info()}\nTonna: {self.tonna}"  


# 11
# class Uchuvchi:
#     def init(self,tajribasi,parvozlar_soni):
#         self.tajriba = tajribasi
#         self.soni = parvozlar_soni
#     def pilot_info(self):
#         return f"Tajribasi: {self.tajriba}\nParvozlar soni: {self.soni}"
# class HarbiyUchuvchi(Uchuvchi):
#     def init(self, tajribasi, parvozlar_soni,lavozimi):
#         super().init(tajribasi, parvozlar_soni)
#         self.lavozimi = lavozimi
#     def data_pilot(self):
#         return f"{self.get_info()}\nLavozimi: {self.lavozimi}"


# 12
# class Kitob:
#     def init(self,varaq,janr):
#         self.varaq = varaq
#         self.janr = janr
#     def get_book(self):
#         return f"Janri: {self.janr}\nVaraqlar soni: {self.varaq}"
# class Darslik(Kitob):
#     def init(self, varaq, janr,fani):
#         super().init(varaq, janr)
#         self.fani = fani
#     def darslik_info(self):
#         return f"{self.get_info()}\nFani: {self.fani}"


# 13
# class Hayvon:
#     def __init__(self,ismi,turi,jinsi):
#         self.ismi = ismi
#         self.turi = turi
#         self.jinsi = jinsi
#     def ovoz(self):
#         if self.turi == "xo'roz":
#             return "qu-qu-ri-qu"
#         if self.turi == "o'rdak":
#             return "g'aq-g'aq"
# class It(Hayvon):
#     def __init__(self, ismi, turi, jinsi):
#         super().__init__(ismi, turi, jinsi)
#     def ovoz(self):
#         return "vov-vov"
# class Mushuk(Hayvon):
#     def __init__(self, ismi, turi, jinsi):
#         super().init(ismi, turi, jinsi)
#     def ovoz(self):
#         return "miyov-miyov"     


# 14
# class Qurilma:
#     def __init__(self,nomi,kompaniya):
#         self.nomi = nomi
#         self.kompaniya = kompaniya
#     def get_qurilma(self):
#         return f"Qurilma nomi: {self.nomi}\nIshlab chiqargan kompaniyasi: {self.kompaniya}"
# class Telefon(Qurilma):
#     def __init__(self, nomi, kompaniya,rusumi,xotira):
#         super().__init__(nomi, kompaniya)
#         self.rusumi = rusumi
#         self.xotira = xotira
#     def get_phone(self):
#         return f"{self.get_info()}\nTelefon rusumi: {self.rusumi}\nXotirasi: {self.xotira}"
# class Noutbuk(Qurilma):
#     def __init__(self, nomi, kompaniya,ddr,xotira,ram):
#         super().__init__(nomi, kompaniya)
#         self.ddr = ddr
#         self.xotira = xotira
#         self.ram = ram
#     def get_noutbook(self):
#         return f"{self.get_info()}\nXotirasi: {self.xotira}\nDDr'i: {self.ddr}\nRAM'i: {self.ram}"


# 15
# class Kompaniya:
#     def __init__(self,kompaniya_nomi,vazifasi):
#         self.nomi = kompaniya_nomi
#         self.vazifa = vazifasi
#     def get_company(self):
#         return f"Kompaniya nomi: {self.nomi}\nIshlab chiqaradigan mahsuloti: {self.vazifa}"
# class Ishchi(Kompaniya):
#     def __init__(self, kompaniya_nomi, vazifasi, lavozimi):
#         super().__init__(kompaniya_nomi, vazifasi)
#         self.lavozimi = lavozimi
#     def get_worker(self):
#         return f"{self.get_info()}\nLavozimi: {self.lavozimi}"


# 16
# class Shaxs:
#     def __init__(self,ismi,yoshi,sana):
#         self.ism = ismi
#         self.yoshi = yoshi
#         self.sana = sana
#     def about_shaxs(self):
#         return f"Ismi: {self.ism}\nYoshi: {self.yoshi}\nTug'ilgan sanasi: {self.sana}"
# class Oquvchi(Shaxs):
#     def __init__(self, ismi, yoshi, sana,maktab,sinf):
#         super().__init__(ismi, yoshi, sana)
#         self.maktab = maktab
#         self.sinf = sinf
#     def about_oquvchi(self):
#         return f"{self.about_shaxs()}\nMaktabi: {self.maktab}\nSinfi: {self.sinf}"


# 17
# class Transport:
#     def __init__(self,nomi,sigimi,qatnov_usuli):
#         self.nomi = nomi
#         self.sigimi = sigimi
#         self.qatnov = qatnov_usuli
#     def get_transport(self):
#         return f"Transport nomi: {self.nomi}\nTransport sig'imi: {self.sigimi}\nQatnov usuli: {self.qatnov}"
# class Avtobus(Transport):
#     def __init__(self, nomi, sigimi, qatnov_usuli, orindiq_soni):
#         super().__init__(nomi, sigimi, qatnov_usuli)
#         self.soni = orindiq_soni
#     def get_avtobus(self):
#         return f"{self.get_transport}\nAvtobusdagi o'rindiqlar soni: {self.soni}"
# class Poyezd(Transport):
#     def __init__(self, nomi, sigimi, qatnov_usuli,vagon_soni):
#         super().__init__(nomi, sigimi, qatnov_usuli)
#         self.vagon = vagon_soni
#     def poyezd_info(self):
#         return f"{self.get_transport()}\nPoyezddagi vagonlar soni: {self.vagon}"


# 18
# class Shaxs:
#     def __init__(self,ismi,yoshi,birth_day):
#         self.ismi = ismi
#         self.yoshi = yoshi
#         self.birthday = birth_day
#     def get_info(self):
#         return f"Ismi: {self.ismi}\nYoshi: {self.yoshi}\nTug'ilgan kuni: {self.birthday}"
# class Talaba(Shaxs):
#     def __init__(self, ismi, yoshi, birth_day,kurs):
#         super().__init__(ismi, yoshi, birth_day)
#         self.kurs = kurs
#     def get_data(self):
#         return f"{self.get_info()}\nO'qiyotgan kursi: {self.kurs}"


# 19
# class Mahsulot:
#     def __init__(self,nomi,turi,narxi):
#         self.nomi = nomi
#         self.turi = turi
#         self.narxi = narxi
#     def about_product(self):
#         return f"Mahsulot nomi: {self.nomi}\nMahsulot turi: {self.turi}\nMahsulot narxi: {self.narxi}"
# class Meva(Mahsulot):
#     def __init__(self, nomi, turi, narxi,kg):
#         super().init(nomi, turi, narxi)
#         self.kg = kg
#     def fruit_data(self):
#         return f"{self.about_product()}\nBundan {self.kg} bor"     




#  class Bino:
#      def __init__(self,qavat_soni,maydoni):
#         self.qavat = qavat_soni
#          self.maydon = maydoni
#      def get_building(self):
#          return f"Qavatlar soni: {self.qavat}\nMaydoni: {self.maydon}"
