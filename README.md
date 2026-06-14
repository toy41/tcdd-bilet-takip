# 🚄 TCDD Akıllı Bilet Takip Sistemi

> Tam bilet olan TCDD seferlerini otomatik takip eder. Ekonomi koltuğu açıldığı anda sana e-posta gönderir.

**UNIV 1011 – Sosyal Sorumluluk Projesi**  
Toygun GALYAN · İsmail Emre HADIMOĞLU · Yasin Şamil MEMNUN · Cihangir KANAT

---

## 📌 Ne Yapar?

- Web arayüzünden kalkış, varış, tarih ve saat bilgisi alır
- Selenium ile TCDD e-bilet sitesini otomatik açar, formu doldurur ve sefer arar
- Seçilen seferin Ekonomi sınıfında boş koltuk çıkana kadar her 30 saniyede bir kontrol eder
- Yer açıldığı an Gmail üzerinden bildirim e-postası gönderir

---

## 🖥️ Ekran Görüntüsü

> *(Buraya proje videosundan bir ekran görüntüsü ekleyebilirsin)*

---

## 🛠️ Kurulum

### 1. Gereksinimler

- Python 3.10+
- Google Chrome (güncel sürüm)

### 2. Kütüphaneleri Kur

```bash
pip install flask selenium webdriver-manager
```

### 3. E-posta Ayarı (Gmail App Password)

`tcdd_selenium.py` dosyasını aç ve şu satırları düzenle:

```python
EMAIL_GONDEREN = "senin@gmail.com"
EMAIL_SIFRE    = "xxxx xxxx xxxx xxxx"   # Gmail App Password (16 haneli)
EMAIL_ALICI    = "senin@gmail.com"
```

**Gmail App Password almak için:**
1. Google Hesabım → Güvenlik → 2 Adımlı Doğrulama'yı aç
2. Arama kutusuna "Uygulama şifreleri" yaz
3. Yeni oluştur → 16 haneli kodu kopyala

### 4. Çalıştır

```bash
python app.py
```

Tarayıcıda şu adresi aç: **http://127.0.0.1:5000**

---

## 🚀 Kullanım

1. **Kalkış** ve **Varış** şehirlerini gir (örn: `Konya`, `İzmit`)
2. **Tarih** seç
3. **Sefer Saati** gir (örn: `16:20`)
4. **Nöbeti Başlat** butonuna bas
5. Chrome otomatik açılır, formu doldurur ve aramaya başlar
6. Yer bulunca inbox'ına mail düşer 📧

---

## 📁 Proje Yapısı

```
tcdd_tracker/
│
├── app.py              # Flask web sunucusu
├── tcdd_selenium.py    # Selenium bot motoru
├── templates/
│   └── index.html      # Web arayüzü
└── README.md
```

---

## ⚙️ Nasıl Çalışır?

```
Kullanıcı (Tarayıcı)
       ↓  Form gönderir
  Flask (app.py)
       ↓  Thread başlatır
Selenium Bot (tcdd_selenium.py)
       ↓  Chrome açar, formu doldurur
  TCDD Sitesi
       ↓  Dolu → 30 sn bekle → tekrar
       ↓  Açıldı → Gmail SMTP
  E-posta Bildirimi 📧
```

---

## ⚠️ Notlar

- Bot, gerçek bilet satın almaz — sadece yer açıldığında seni bilgilendirir
- TCDD'nin sistemine gereksiz yük bindirmemek için kontrol aralığı 30 saniye olarak ayarlanmıştır
- Kişisel kullanım amaçlıdır

---

## 📄 Lisans

MIT License — Özgürce kullanabilirsin.
