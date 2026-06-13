from flask import Flask, render_template, request, jsonify
import threading
from tcdd_selenium import bilet_takip_motoru 

app = Flask(__name__)

@app.route('/')
def ana_sayfa():
    return render_template('index.html')

@app.route('/baslat', methods=['POST'])
def baslat():
    veriler = request.json
    
    # MUHTEŞEM TEMİZLEYİCİ: Boşlukları sil ve Türkçe harfleri doğru büyüt
    kalkis = veriler['kalkis'].strip().replace('i', 'İ').replace('ı', 'I').upper()
    varis = veriler['varis'].strip().replace('i', 'İ').replace('ı', 'I').upper()
    saat = veriler['saat'].strip()
    tarih_tam = veriler['tarih'] 
    
    try:
        gun = tarih_tam.split('-')[2].lstrip('0') 
    except:
        gun = "1"

    print(f"🌐 SİTEDEN EMİR GELDİ: {kalkis} -> {varis} | Gün: {gun} | Saat: {saat}")
    
    thread = threading.Thread(target=bilet_takip_motoru, args=(kalkis, varis, gun, saat))
    thread.start()
    
    return jsonify({"durum": "Bot arka planda başlatıldı!"})

if __name__ == '__main__':
    app.run(debug=True)