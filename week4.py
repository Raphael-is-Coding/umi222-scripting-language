url = "ali"
arr = ["15:12 İsrailin asıl hedefi ortaya çıktı! Pezeşkiyanın oğlu o gerçeği ilk kez açıkladı",
"14:56 Bu ne zulümdür?! Filistin topraklarını gasbeden İsrailliler, Batı Şeriada 5 Filistinliyi darp etti",
"14:54 İsrail korkudan sığınaklara indi, İran aslanlar gibi meydanlarda! İşte İran ve İsrail sokaklarından ilk görüntüler",
"14:48 Orta Doğu yangın yeri! Kornelius: Gelişmeleri yakından izliyoruz",
"14:40 Ortadoğu'da hava sahası kapandı: THY'den 10 ülkeye iptal kararı",
"14:26 Arıkandan İslam dünyasına birlik olma çağrısı",
]
for i in range(1,31,1):
    if i < 10:
        print(url+"0"+str(i))
    else:
        print(url+str(i))

for i in arr:
    print(i)

for i in arr:
    k1=(i.split(" "))
    w1= " "

for word in range(len(k1)):
    if word==0:
        pass
    else:
        w1+=ki[word]+""
    print(w1)
