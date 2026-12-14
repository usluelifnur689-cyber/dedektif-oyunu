# DEDEKTİF OYUNU - Pencereli Sürüm (tkinter)
# Konsol oyununun görsel hali: aynı vakalar, aynı mantık.
# Artık yazı yazmak yerine butonlara tıklıyorsun.
#
# Çalıştırmak için:  python dedektif_gui.py

import tkinter as tk
from tkinter import messagebox

# ---------------------------------------------------
# 1) RENKLER VE YAZI TİPİ
# Renkleri tek yerde tutuyoruz; değiştirmek istersen sadece burayı düzenle.
# ---------------------------------------------------
ARKA_PLAN = "#1b1d27"
KART = "#262936"
KART_ACIK = "#323649"
YAZI = "#e9e9f0"
SOLUK = "#9a9db0"
VURGU = "#f0b429"
KIRMIZI = "#d64545"
YESIL = "#34c27a"
MAVI = "#7fb3ff"
FONT = "Segoe UI"

# ---------------------------------------------------
# 2) VERİLER: Vakalar (konsol sürümündekiyle aynı)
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
# 3) OYUN SINIFI
# Pencere uygulamalarında her şeyi bir "sınıf" (class) içinde toplarız.
# self = "bu oyunun kendisi"; self.kalan_hak gibi değişkenler oyun boyunca
# yaşar, böylece fonksiyonlar arasında kolayca paylaşılır.
# ---------------------------------------------------
class DedektifOyunu:
    def __init__(self, root):
        self.root = root
        root.title("Dedektif Oyunu")
        root.geometry("1100x700")
        root.minsize(1000, 640)
        root.configure(bg=ARKA_PLAN)

        self.ekran = None        # şu an gösterilen ekran (Frame)
        self.pencere = None      # suçlama penceresi (açıksa)
        self.oyunda = False      # şu an bir vaka oynanıyor mu?
        self.vaka_secim_ekrani()

    # ---------- Yardımcı fonksiyonlar ----------
    def yeni_ekran(self):
        """Eski ekranı siler, boş yeni bir ekran açar."""
        if self.ekran is not None:
            self.ekran.destroy()
        self.ekran = tk.Frame(self.root, bg=ARKA_PLAN)
        self.ekran.pack(fill="both", expand=True)
        return self.ekran

    def buton(self, ust, metin, komut, renk=KART_ACIK, yazi=YAZI, **ayar):
        """Tüm butonları aynı görünümde yapan küçük fabrika."""
        return tk.Button(ust, text=metin, command=komut, bg=renk, fg=yazi,
                         activebackground=VURGU, activeforeground="#000000",
                         relief="flat", bd=0, cursor="hand2",
                         font=(FONT, 11), padx=14, pady=10, **ayar)

    # ---------- Ekran 1: Vaka seçimi ----------
    def vaka_secim_ekrani(self):
        self.oyunda = False
        ekran = self.yeni_ekran()

        tk.Label(ekran, text="DEDEKTİF OYUNU", font=(FONT, 34, "bold"),
                 bg=ARKA_PLAN, fg=VURGU).pack(pady=(70, 6))
        tk.Label(ekran, text="Hangi vakayı çözmek istersin?", font=(FONT, 14),
                 bg=ARKA_PLAN, fg=SOLUK).pack(pady=(0, 24))

        for no, vaka in vakalar.items():
            kart = tk.Frame(ekran, bg=KART)
            kart.pack(pady=8)
            # lambda n=no: butonun hangi vakaya ait olduğunu "hatırlaması" için
            self.buton(kart, f"Vaka {no}:  {vaka['baslik']}",
                       lambda n=no: self.oyunu_baslat(n),
                       renk=KART_ACIK, width=44).pack(padx=10, pady=(10, 4))
            tk.Label(kart, text=vaka["ozet"][0], font=(FONT, 10), bg=KART,
                     fg=SOLUK, wraplength=420).pack(padx=10, pady=(0, 10))

        self.buton(ekran, "Çıkış", self.root.destroy,
                   renk=ARKA_PLAN, yazi=SOLUK).pack(pady=24)

    # ---------- Oyunu başlat ----------
    def oyunu_baslat(self, no):
        self.vaka = vakalar[no]
        self.kalan_hak = self.vaka["soru_hakki"]
        self.toplam_soru = 0
        self.ipuclari = []
        self.secili_supheli = None
        self.oyunda = True

        self.oyun_ekrani()
        self.konus("VAKA DOSYASI AÇILDI", "baslik")
        for satir in self.vaka["ozet"]:
            self.konus(satir, "ozet")
        self.konus("Soldan bir şüpheli seç, sonra ona soracağın soruyu seç.", "uyari")

    # ---------- Ekran 2: Oyun ekranı ----------
    def oyun_ekrani(self):
        ekran = self.yeni_ekran()

        # Üst çubuk: vaka adı + kalan hak
        ust = tk.Frame(ekran, bg=KART)
        ust.pack(fill="x")
        tk.Label(ust, text=self.vaka["baslik"], font=(FONT, 18, "bold"),
                 bg=KART, fg=VURGU).pack(side="left", padx=20, pady=14)
        self.hak_etiketi = tk.Label(ust, text="", font=(FONT, 14, "bold"),
                                    bg=KART, fg=YAZI)
        self.hak_etiketi.pack(side="right", padx=20)

        # Alt çubuk (ortadan önce yerleştiriyoruz ki aşağıya yapışsın)
        alt = tk.Frame(ekran, bg=ARKA_PLAN)
        alt.pack(side="bottom", fill="x", padx=16, pady=12)
        self.buton(alt, "Ana menü", self.ana_menuye_don,
                   renk=KART, yazi=SOLUK).pack(side="left")
        self.buton(alt, "SUÇLAMADA BULUN", self.suclama_penceresi,
                   renk=KIRMIZI, yazi="#ffffff").pack(side="right")

        # Orta alan: 3 sütun (şüpheliler | sorgu | defter)
        orta = tk.Frame(ekran, bg=ARKA_PLAN)
        orta.pack(fill="both", expand=True, padx=16, pady=(14, 0))
        orta.columnconfigure(1, weight=1)   # ortadaki sütun genişlesin
        orta.rowconfigure(0, weight=1)

        # Sol: şüpheli butonları
        sol = tk.Frame(orta, bg=ARKA_PLAN)
        sol.grid(row=0, column=0, sticky="ns", padx=(0, 12))
        tk.Label(sol, text="ŞÜPHELİLER", font=(FONT, 10, "bold"),
                 bg=ARKA_PLAN, fg=SOLUK).pack(anchor="w", pady=(0, 6))
        self.supheli_dugmeleri = {}
        for no, supheli in self.vaka["supheliler"].items():
            d = self.buton(sol, supheli["isim"],
                           lambda n=no: self.supheli_sec(n),
                           renk=KART, anchor="w", justify="left",
                           wraplength=210, width=24)
            d.pack(fill="x", pady=4)
            self.supheli_dugmeleri[no] = d

        # Orta: konuşma alanı + soru butonları
        merkez = tk.Frame(orta, bg=KART)
        merkez.grid(row=0, column=1, sticky="nsew")
        self.konusma = tk.Text(merkez, bg=KART, fg=YAZI, font=(FONT, 12),
                               wrap="word", relief="flat", padx=16, pady=14,
                               height=10, cursor="arrow", state="disabled")
        self.konusma.pack(fill="both", expand=True)
        self.konusma.tag_configure("baslik", foreground=VURGU,
                                   font=(FONT, 12, "bold"), spacing1=10)
        self.konusma.tag_configure("ozet", foreground=SOLUK)
        self.konusma.tag_configure("soru", foreground=MAVI, spacing1=6)
        self.konusma.tag_configure("cevap", foreground=YAZI, spacing3=8)
        self.konusma.tag_configure("uyari", foreground=SOLUK,
                                   font=(FONT, 11, "italic"))
        self.konusma.tag_configure("onemli", foreground=KIRMIZI,
                                   font=(FONT, 12, "bold"), spacing1=10)
        self.soru_alani = tk.Frame(merkez, bg=KART)
        self.soru_alani.pack(fill="x", padx=12, pady=(0, 12))

        # Sağ: dedektif defteri
        sag = tk.Frame(orta, bg=ARKA_PLAN)
        sag.grid(row=0, column=2, sticky="ns", padx=(12, 0))
        tk.Label(sag, text="DEDEKTİF DEFTERİ", font=(FONT, 10, "bold"),
                 bg=ARKA_PLAN, fg=SOLUK).pack(anchor="w", pady=(0, 6))
        self.defter = tk.Text(sag, bg=KART_ACIK, fg=YAZI, font=(FONT, 10),
                              wrap="word", relief="flat", padx=12, pady=10,
                              width=34, cursor="arrow", state="disabled")
        self.defter.pack(fill="y", expand=True)

        self.hak_guncelle()

    # ---------- Küçük ekran güncelleme fonksiyonları ----------
    def konus(self, metin, etiket="cevap"):
        """Konuşma alanının sonuna bir satır yazar."""
        self.konusma.config(state="normal")      # yazmak için kilidi aç
        self.konusma.insert("end", metin + "\n", etiket)
        self.konusma.config(state="disabled")    # tekrar kilitle
        self.konusma.see("end")                  # en alta kaydır

    def defter_yaz(self, kayit):
        self.defter.config(state="normal")
        self.defter.insert("end", f"{len(self.ipuclari)}. {kayit}\n\n")
        self.defter.config(state="disabled")
        self.defter.see("end")

    def hak_guncelle(self):
        self.hak_etiketi.config(text=f"Kalan soru hakkı: {self.kalan_hak}")

    def soru_alanini_temizle(self):
        for parca in self.soru_alani.winfo_children():
            parca.destroy()

    # ---------- Oyun akışı ----------
    def supheli_sec(self, no):
        if self.kalan_hak == 0:
            return
        self.secili_supheli = no
        supheli = self.vaka["supheliler"][no]

        # Seçili şüpheliyi renkle vurgula
        for n, d in self.supheli_dugmeleri.items():
            if n == no:
                d.config(bg=VURGU, fg="#000000")
            else:
                d.config(bg=KART, fg=YAZI)

        self.konus(f"— {supheli['isim']} sorgulanıyor —", "baslik")

        # Soru butonlarını yeniden oluştur
        self.soru_alanini_temizle()
        for i, soru in enumerate(supheli["sorular"]):
            self.buton(self.soru_alani, soru, lambda k=i: self.soru_sor(k),
                       renk=KART_ACIK, anchor="w").pack(fill="x", pady=3)

    def soru_sor(self, i):
        if self.kalan_hak == 0:
            return
        supheli = self.vaka["supheliler"][self.secili_supheli]
        soru = supheli["sorular"][i]
        cevap = supheli["cevaplar"][i]
        kisa_isim = supheli["isim"].split(" (")[0]   # "Selin (Doktora...)" -> "Selin"

        self.konus(f"Sen: {soru}", "soru")
        self.konus(f"{kisa_isim}: \"{cevap}\"", "cevap")

        kayit = f"{supheli['isim']}\n“{soru}”\n→ {cevap}"
        if kayit in self.ipuclari:
            self.konus("(Bu soruyu zaten sormuştun, hak harcanmadı.)", "uyari")
            return

        self.ipuclari.append(kayit)
        self.defter_yaz(kayit)
        self.kalan_hak = self.kalan_hak - 1
        self.toplam_soru = self.toplam_soru + 1
        self.hak_guncelle()

        if self.kalan_hak == 0:
            self.hak_bitti()

    def hak_bitti(self):
        self.soru_alanini_temizle()
        self.konus("Soru hakkın bitti! Şimdi suçluyu seçme zamanı.", "onemli")
        for d in self.supheli_dugmeleri.values():
            d.config(state="disabled")
        # 1,2 saniye sonra suçlama penceresini otomatik aç
        self.root.after(1200, self.suclama_penceresi)

    def ana_menuye_don(self):
        if messagebox.askyesno("Ana menü",
                               "Bu vakayı bırakıp ana menüye dönmek istiyor musun?"):
            self.vaka_secim_ekrani()

    # ---------- Suçlama penceresi ----------
    def suclama_penceresi(self):
        if not self.oyunda:
            return
        if self.pencere is not None and self.pencere.winfo_exists():
            return                                 # zaten açık

        self.pencere = tk.Toplevel(self.root)
        p = self.pencere
        p.title("Suçlama")
        p.configure(bg=ARKA_PLAN)
        p.geometry("460x380")
        p.transient(self.root)
        p.grab_set()                               # arka pencereyi kilitle

        tk.Label(p, text="Suçlu kim?", font=(FONT, 22, "bold"),
                 bg=ARKA_PLAN, fg=VURGU).pack(pady=(26, 4))
        tk.Label(p, text="Kararını verdin mi, dedektif?", font=(FONT, 11),
                 bg=ARKA_PLAN, fg=SOLUK).pack(pady=(0, 16))
        for no, supheli in self.vaka["supheliler"].items():
            self.buton(p, supheli["isim"], lambda n=no: self.karar_ver(n),
                       renk=KART, width=32).pack(pady=5)
        self.buton(p, "Vazgeç", p.destroy, renk=ARKA_PLAN,
                   yazi=SOLUK).pack(pady=(10, 0))

    def karar_ver(self, secilen):
        self.pencere.destroy()
        self.oyunda = False
        self.sonuc_ekrani(secilen == self.vaka["gercek_suclu"], secilen)

    # ---------- Ekran 3: Sonuç ----------
    def sonuc_ekrani(self, dogru, secilen):
        ekran = self.yeni_ekran()
        gercek = self.vaka["supheliler"][self.vaka["gercek_suclu"]]["isim"]

        if dogru:
            baslik, renk = "TEBRİKLER!", YESIL
            mesaj = "Doğru kişiyi yakaladın.\n" + self.vaka["cozum"]
        else:
            baslik, renk = "YANLIŞ KİŞİ...", KIRMIZI
            yanlis = self.vaka["supheliler"][secilen]["isim"]
            mesaj = (f"{yanlis} suçsuzdu.\n"
                     f"Gerçek suçlu: {gercek}\n" + self.vaka["cozum"])

        tk.Label(ekran, text=baslik, font=(FONT, 36, "bold"),
                 bg=ARKA_PLAN, fg=renk).pack(pady=(90, 10))
        tk.Label(ekran, text=mesaj, font=(FONT, 15), bg=ARKA_PLAN,
                 fg=YAZI, justify="center").pack(pady=10)
        tk.Label(ekran, text=f"Toplam {self.toplam_soru} soru sordun.",
                 font=(FONT, 13), bg=ARKA_PLAN, fg=SOLUK).pack(pady=(10, 30))
        self.buton(ekran, "Başka bir vaka oyna", self.vaka_secim_ekrani,
                   renk=VURGU, yazi="#000000").pack(pady=6)
        self.buton(ekran, "Çıkış", self.root.destroy,
                   renk=KART, yazi=SOLUK).pack(pady=6)


# ---------------------------------------------------
# 4) PROGRAMI BAŞLAT
# ---------------------------------------------------
pencere = tk.Tk()
oyun = DedektifOyunu(pencere)
pencere.mainloop()
