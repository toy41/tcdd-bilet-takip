import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

EMAIL_GONDEREN = "toygargalyan@gmail.com"
EMAIL_SIFRE    = "yuqy rdpj kehr hoes"
EMAIL_ALICI    = "toygargalyan@gmail.com"

def mail_gonder(kalkis, varis, saat):
    print("✉️ E-posta gönderiliyor...")
    konu = f"🎫 TCDD YER AÇILDI: {kalkis} -> {varis} | {saat}"
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:520px;margin:auto;">
      <div style="background:#1a3a5c;color:white;padding:16px 20px;border-radius:8px 8px 0 0;">
        <h2 style="margin:0;font-size:18px;">🚄 TCDD Akıllı Bilet Takip Sistemi</h2>
      </div>
      <div style="background:#f0fdf4;border:1px solid #86efac;padding:16px 20px;">
        <h3 style="color:#15803d;margin:0 0 8px;">✅ Ekonomi koltuğu açıldı!</h3>
        <p style="margin:0;color:#166534;">{saat} seferinde boş yer var. Hemen sistemi kontrol et!</p>
      </div>
      <div style="text-align:center; padding: 20px;">
        <a href="https://ebilet.tcddtasimacilik.gov.tr/" 
           style="background:#1a3a5c;color:white;padding:10px 28px;border-radius:6px;text-decoration:none;font-weight:600;">
          Bilet Almaya Git →
        </a>
      </div>
    </div>
    """
    msg = MIMEMultipart("alternative")
    msg["Subject"] = konu
    msg["From"] = EMAIL_GONDEREN
    msg["To"] = EMAIL_ALICI
    msg.attach(MIMEText(html, "html", "utf-8"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
            s.login(EMAIL_GONDEREN, EMAIL_SIFRE)
            s.sendmail(EMAIL_GONDEREN, EMAIL_ALICI, msg.as_string())
        print("✅ E-posta başarıyla gönderildi!")
    except Exception as e:
        print(f"❌ E-posta gönderim hatası: {e}")


def bilet_takip_motoru(kalkis, varis, gun, saat):
    print(f"🤖 BOT BAŞLATILDI: {kalkis} -> {varis} | {saat}")
    
    options = webdriver.ChromeOptions()
    # options.add_argument('--headless') # Test bittikten sonra burayı açabilirsin
    options.add_argument('--window-size=1920,1080')
    options.add_experimental_option("detach", True) 
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 15) 
    kontrol_sayisi = 1

    while True:
        print(f"\n{'='*40}\n🔄 KONTROL #{kontrol_sayisi} BAŞLIYOR\n{'='*40}")
        try:
            print("Adım 1: Siteye giriliyor...")
            driver.get("https://ebilet.tcddtasimacilik.gov.tr/")
            time.sleep(4) 
            
            inputs = driver.find_elements(By.TAG_NAME, "input")
            gorunur_kutular = [k for k in inputs if k.is_displayed() and k.get_attribute("type") != "hidden"]
            nereden = gorunur_kutular[0]
            nereye = gorunur_kutular[1]

            print("Adım 2: Kalkış ve Varış şehirleri giriliyor...")
            nereden.click()
            time.sleep(0.5)
            nereden.send_keys(kalkis)
            time.sleep(2) 
            k_secenek = wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{kalkis.upper()}')]")))
            driver.execute_script("arguments[0].click();", k_secenek)
            time.sleep(1)
            
            nereye.click()
            time.sleep(0.5)
            nereye.send_keys(varis)
            time.sleep(2) 
            v_secenek = wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{varis.upper()}')]")))
            driver.execute_script("arguments[0].click();", v_secenek)
            time.sleep(1)
            
            print(f"Adım 3: Takvimden ayın {gun}. günü seçiliyor...")
            tarih_kutusu = wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Gidiş Tarihi')]")))
            driver.execute_script("arguments[0].click();", tarih_kutusu)
            time.sleep(1.5)
            gun_sec = wait.until(EC.presence_of_element_located((By.XPATH, f"//td[not(contains(@class, 'disabled')) and normalize-space()='{gun}']")))
            driver.execute_script("arguments[0].click();", gun_sec)
            time.sleep(1)

            print("Adım 4: Sefer Ara butonuna basılıyor...")
            ara_butonu = wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Sefer Ara') or contains(text(), 'SEFER ARA')]")))
            driver.execute_script("arguments[0].click();", ara_butonu)
            time.sleep(5) 
            
            print("Adım 4.5: Gizli seferler yüklensin diye sayfa en aşağı kaydırılıyor...")
            driver.execute_script("window.scrollTo(0, 1000);")
            time.sleep(1.5)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

            print(f"Adım 5: {saat} seferinin GÖRÜNÜR olanı aranıyor...")
            butun_saatler = driver.find_elements(By.XPATH, f"//*[normalize-space(text())='{saat}']")
            
            kart_acildi = False
            for su_anki_saat in butun_saatler:
                # Ekranda gizli olan mobil elementleri es geç, sadece GERÇEK görüneni bul!
                if su_anki_saat.is_displayed():
                    # Üst mavi menünün altında kalmasın diye sayfayı tam ortala
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", su_anki_saat)
                    time.sleep(1.5)
                    
                    # 18:20'deki o engelleri delen meşhur JS Tıklaması:
                    driver.execute_script("arguments[0].click();", su_anki_saat)
                    print("✅ Ekranda görünen doğru bilet kartı başarıyla açıldı!")
                    kart_acildi = True
                    break
            
            if not kart_acildi:
                raise Exception(f"Ekranda görünür durumda bir {saat} seferi bulunamadı!")
            
            time.sleep(4) # Kartın aşağı doğru tamamen akması için bekleme süresi

            print("Adım 6: Sadece aktif ve görünür olan Ekonomi sınıfı kutusu taranıyor...")
            kutu_metni = ""
            
            # Sayfadaki bütün trenlerin ekonomi kutularını topla
            ekonomi_kutulari = driver.find_elements(By.XPATH, "//*[normalize-space(.)='EKONOMİ']/ancestor::*[contains(@class, 'vagon') or contains(@class, 'box') or contains(@class, 'card')]")
            
            # Sadece bizim az önce tıkladığımız ve şu an ekranda GÖRÜNÜR olan kutuyu oku!
            for kutu in ekonomi_kutulari:
                if kutu.is_displayed():
                    kutu_metni = kutu.text.strip().upper()
                    print(f"🔍 Aktif Ekonomi Kutusundan Okunan Metin: '{kutu_metni.replace(chr(10), ' ')}'")
                    break

            if not kutu_metni or len(kutu_metni) < 5:
                 print("⚠️ Uyarı: Ekonomi kutusu içeriği boş döndü. Tekrar deneniyor...")
                 time.sleep(5)
                 kontrol_sayisi += 1
                 continue

            if "DOLU" in kutu_metni:
                print("❌ EKONOMİ sınıfı hala DOLU.")
                print("⏳ 30 saniye bekleniyor...")
                time.sleep(30)
                kontrol_sayisi += 1
            elif any(c.isdigit() for c in kutu_metni) or "₺" in kutu_metni or "TL" in kutu_metni:
                print("⚡ YER AÇILDI! Bilet yakalandı!")
                mail_gonder(kalkis, varis, saat)
                print("🎉 Bot görevini başarıyla tamamladı.")
                break 
            else:
                print("⚠️ Uyarı: Kutu belirsiz döndü. Tekrar deneniyor...")
                time.sleep(5)
                kontrol_sayisi += 1

        except Exception as e:
            print(f"⚠️ Bir hata veya takılma oluştu: {e}")
            time.sleep(5)
            kontrol_sayisi += 1

if __name__ == "__main__":
    # Test etmek istersen doğrudan buradan da çalıştırabilirsin
    bilet_takip_motoru("KONYA", "İZMİT", "22", "16:39")