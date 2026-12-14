# DEDEKTİF OYUNU - Aşama 3 (Birden Fazla Vaka)
# Aşama 2'ye eklenenler:
#   - Tüm vakalar "vakalar" sözlüğünde duruyor (şimdilik 2 vaka)
#   - Oyun başında vaka seçiliyor (vaka_sec)
#   - Oyunun tamamı oyna(vaka) fonksiyonunun içine alındı
#   - Oyun bitince "başka vaka oynamak ister misin?" sorusu geliyor

# ---------------------------------------------------
# 1) VERİLER: Tüm vakalar burada
# ---------------------------------------------------
vakalar = {
    "1": {
        "baslik": "KAYIP ÇİP DAVASI",
        "ozet": [
            "Üniversite laboratuvarından değerli bir kuantum çipi çalındı.",
            "Olay, bugün saat 15:00 civarında gerçekleşti.",
        ],
        "soru_hakki": 3,
        "gercek_suclu": "1",
        "cozum": "Selin çipi kasadan almıştı.",
        "supheliler": {
            "1": {
                "isim": "Selin (Doktora öğrencisi)",
                "sorular": [
                    "Olay saatinde neredeydin?",
                    "Diğer şüpheliler hakkında ne biliyorsun?",
                    "Çipi en son ne zaman gördün?",
                ],
                "cevaplar": [
                    "Saat 15:00'te kantindeydim, Mehmet'le birlikte çay içtik.",
                    "Dr. Ayşe toplantıdaydı. Mehmet de son günlerde çok tuhaf davranıyordu.",
                    "Sabah 10 civarı gördüm, o sırada kasa kilitliydi.",
                ],
            },
            "2": {
                "isim": "Mehmet (Güvenlik görevlisi)",
                "sorular": [
                    "Olay saatinde neredeydin?",
                    "Diğer şüpheliler hakkında ne biliyorsun?",
                    "Çipi en son ne zaman gördün?",
                ],
                "cevaplar": [
                    "Ben kütüphanedeydim, geç kalmış bir kitabı iade ettim.",
                    "Selin son zamanlarda laboratuvardan geç saatlerde çıkıyordu.",
                    "Ben kasaya giremem, sadece laboratuvar personeli girebilir.",
                ],
            },
            "3": {
                "isim": "Dr. Ayşe (Proje yürütücüsü)",
                "sorular": [
                    "Olay saatinde neredeydin?",
                    "Diğer şüpheliler hakkında ne biliyorsun?",
                    "Çipi en son ne zaman gördün?",
                ],
                "cevaplar": [
                    "14:30 ile 16:00 arası toplantıdaydım, 10 kişi beni gördü.",
                    "Mehmet'i saat 15:00'te kütüphanede gördüm, kitap iade ediyordu.",
                    "Saat 14:00'te kasadaydı, kontrol ettim.",
                ],
            },
        },
    },
    "2": {
        "baslik": "MÜZEDEN KAYBOLAN TABLO",
        "ozet": [
            "Şehir müzesinden değerli bir tablo çalındı.",
            "Olay dün akşam, müze kapandıktan sonra, saat 20:00 civarında gerçekleşti.",
        ],
        "soru_hakki": 3,
        "gercek_suclu": "3",
        "cozum": "Orhan tabloyu müze kapandıktan sonra salondan almıştı.",
        "supheliler": {
            "1": {
                "isim": "Kemal (Müze rehberi)",
                "sorular": [
                    "Olay saatinde neredeydin?",
                    "Kapanıştan sonra kimi gördün?",
                    "Tabloyu en son ne zaman gördün?",
                ],
                "cevaplar": [
                    "Saat 20:00'de giriş kapısında nöbet değişimi yapıyordum.",
                    "Zeynep'i saat 20:00'de müze deposunda gördüm, envanter sayıyordu.",
                    "Saat 17:00'de salonda gördüm, sigorta fotoğrafı çekiliyordu.",
                ],
            },
            "2": {
                "isim": "Zeynep (Restoratör)",
                "sorular": [
                    "Olay saatinde neredeydin?",
                    "Kapanıştan sonra kimi gördün?",
                    "Tabloyu en son ne zaman gördün?",
                ],
                "cevaplar": [
                    "Saat 20:00'de depoda envanter sayıyordum, yaklaşık bir saat sürdü.",
                    "Kemal'i giriş kapısında gördüm. Orhan'ı o akşam hiç görmedim.",
                    "Kapanıştan önce yerindeydi, çerçevesini kontrol etmiştim.",
                ],
            },
            "3": {
                "isim": "Orhan (Kafe işletmecisi)",
                "sorular": [
                    "Olay saatinde neredeydin?",
                    "Kapanıştan sonra kimi gördün?",
                    "Tabloyu en son ne zaman gördün?",
                ],
                "cevaplar": [
                    "Saat 20:00'de Zeynep'le kafede kahve içiyorduk, uzun sohbet ettik.",
                    "Kemal kapıdaydı, başka kimseyi görmedim.",
                    "Ben salonlara hiç girmem, tablolarla pek ilgim yok.",
                ],
            },
        },
    },
}


# ---------------------------------------------------
# 2) FONKSİYONLAR
# ---------------------------------------------------
# YENİ: Oyuncuya vaka seçtiriyor ve seçilen vakayı geri veriyor
def vaka_sec():
    print("=" * 50)
    print("   DEDEKTİF OYUNU")
    print("=" * 50)
    print("Hangi vakayı çözmek istersin?")
    for no in vakalar:
        print(f"  {no} - {vakalar[no]['baslik']}")

    while True:
        secim = input("Vaka numarası: ")
        if secim in vakalar:
            return vakalar[secim]     # seçilen vakayı geri ver
        print("Geçersiz seçim, tekrar dene.")


# Artık hangi vakanın anlatılacağını dışarıdan alıyor
def olayi_anlat(vaka):
    print("\n" + "=" * 50)
    print(f"   {vaka['baslik']}")
    print("=" * 50)
    for satir in vaka["ozet"]:
        print(satir)
    print("Üç şüpheli var:")
    for no in vaka["supheliler"]:
        print(f"  {no} - {vaka['supheliler'][no]['isim']}")
    print(f"\nToplam {vaka['soru_hakki']} soru sorma hakkın var. Dikkatli kullan!")
    print("İpucu: Aldığın cevaplar not defterine kaydedilir (menüde 5).")


def sorgula(vaka, no, ipuclari):
    supheli = vaka["supheliler"][no]
    print(f"\n--- {supheli['isim']} sorgulanıyor ---")

    for i in range(len(supheli["sorular"])):
        print(f"  {i + 1} - {supheli['sorular'][i]}")

    while True:
        secim = input("Hangi soruyu soracaksın? ")
        if secim.isdigit() and 1 <= int(secim) <= len(supheli["sorular"]):
            break
        print("Geçersiz seçim, tekrar dene.")

    soru = supheli["sorular"][int(secim) - 1]
    cevap = supheli["cevaplar"][int(secim) - 1]
    print(f"\n{supheli['isim']}: \"{cevap}\"")

    kayit = f"{supheli['isim']} - \"{soru}\" -> {cevap}"
    if kayit not in ipuclari:
        ipuclari.append(kayit)
        print("(Not defterine eklendi.)")


def ipuclari_goster(ipuclari):
    print("\n" + "-" * 50)
    print("   DEDEKTİF DEFTERİ")
    print("-" * 50)
    if len(ipuclari) == 0:
        print("Henüz hiç ipucun yok. Birini sorgula!")
    else:
        for sira, kayit in enumerate(ipuclari, start=1):
            print(f"{sira}. {kayit}")
    print("-" * 50)


# YENİ: Bir vakanın oynanışının tamamı bu fonksiyonun içinde.
# ipuclari, kalan_hak ve toplam_soru burada tanımlandığı için
# her yeni oyunda sıfırdan başlıyor.
def oyna(vaka):
    ipuclari = []
    toplam_soru = 0
    kalan_hak = vaka["soru_hakki"]

    olayi_anlat(vaka)

    while kalan_hak > 0:
        print(f"\nKalan soru hakkın: {kalan_hak}")
        for no in vaka["supheliler"]:
            print(f"{no} - {vaka['supheliler'][no]['isim']} sorgula")
        print("4 - Suçlamada bulun (oyunu bitir)")
        print("5 - Not defterime bak (hak harcamaz)")
        secim = input("Seçimin: ")

        if secim in vaka["supheliler"]:
            sorgula(vaka, secim, ipuclari)
            kalan_hak = kalan_hak - 1
            toplam_soru = toplam_soru + 1
        elif secim == "4":
            break
        elif secim == "5":
            ipuclari_goster(ipuclari)
        else:
            print("Geçersiz seçim, 1-5 arasında bir sayı gir.")

    if kalan_hak == 0:
        print("\nSoru hakkın bitti! Şimdi karar vakti.")

    ipuclari_goster(ipuclari)

    print("\nSuçlu kim sence?")
    for no in vaka["supheliler"]:
        print(f"  {no} - {vaka['supheliler'][no]['isim']}")

    while True:
        suclama = input("Suçladığın kişi (1-3): ")
        if suclama in vaka["supheliler"]:
            break
        print("Geçersiz seçim, tekrar dene.")

    if suclama == vaka["gercek_suclu"]:
        print("\nTEBRİKLER! Doğru kişiyi yakaladın. " + vaka["cozum"])
    else:
        gercek = vaka["supheliler"][vaka["gercek_suclu"]]["isim"]
        print(f"\nYanlış kişiyi suçladın... Gerçek suçlu şuydu: {gercek}.")
    print(f"Toplam {toplam_soru} soru sordun.")


# ---------------------------------------------------
# 3) ANA PROGRAM
# ---------------------------------------------------
while True:
    secilen_vaka = vaka_sec()
    oyna(secilen_vaka)

    tekrar = input("\nBaşka bir vaka oynamak ister misin? (e/h): ")
    if tekrar.lower() != "e":
        break

print("Görüşmek üzere, dedektif!")
