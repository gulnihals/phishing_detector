# Phishing Tespit Sistemi - Versiyon 1.0

def url_analiz_et(url):
    """URL'i analiz eder ve şüpheli özellikleri kontrol eder"""
    
    skor = 0  # Şüphe skoru (yüksek = tehlikeli)
    tehlikeler = []  # Bulunan tehlikeli özellikler
    
    print(f"\n Analiz ediliyor: {url}\n")
    print("-" * 50)
    
    # 1. KONTROL: @ işareti var mı?
    if '@' in url:
        skor += 20
        tehlikeler.append(" URL'de @ işareti bulundu (çok şüpheli!)")
    
    # 2. KONTROL: Çok fazla tire var mı?
    tire_sayisi = url.count('-')
    if tire_sayisi > 4:
        skor += 15
        tehlikeler.append(f" URL'de çok fazla tire var ({tire_sayisi} adet)")
    
    # 3. KONTROL: HTTPS var mı?
    if not url.startswith('https://'):
        skor += 25
        tehlikeler.append(" Güvenli HTTPS bağlantısı yok!")
    
    # 4. KONTROL: IP adresi kullanılmış mı?
    import re
    ip_pattern = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'
    if re.search(ip_pattern, url):
        skor += 30
        tehlikeler.append(" URL'de IP adresi kullanılmış (çok şüpheli!)")
    
    # 5. KONTROL: URL çok mu uzun?
    if len(url) > 75:
        skor += 10
        tehlikeler.append(f" URL çok uzun ({len(url)} karakter)")
    
    # 6. KONTROL: Şüpheli kelimeler var mı?
    suhpheli_kelimeler = ['verify', 'account', 'update', 'secure', 'banking', 'login', 'signin']
    for kelime in suhpheli_kelimeler:
        if kelime in url.lower():
            skor += 10
            tehlikeler.append(f" Şüpheli kelime bulundu: '{kelime}'")
            break
    
    # Sonuçları göster
    print("\n BULGULAR:")
    if tehlikeler:
        for tehlike in tehlikeler:
            print(tehlike)
    else:
        print(" Şüpheli özellik bulunamadı")
    
    print(f"\n Şüphe Skoru: {skor}/100")
    print("-" * 50)
    
    # Karar ver
    if skor >= 50:
        print(" SONUÇ: Bu site muhtemelen PHİSHİNG! ❌")
        print(" Tavsiye: Bu siteye GİRMEYİN!")
    elif skor >= 25:
        print(" SONUÇ: Bu site şüpheli görünüyor")
        print(" Tavsiye: Dikkatli olun, kişisel bilgi GİRMEYİN")
    else:
        print(" SONUÇ: Bu site güvenli görünüyor")
        print(" Tavsiye: Yine de dikkatli olun")
    
    print("-" * 50)


# Program başlangıcı
print("=" * 50)
print("           PHİSHİNG TESPİT SİSTEMİ  ")
print("=" * 50)

# Kullanıcıdan URL al
url = input("\nKontrol etmek istediğiniz URL'i girin: ")

# Analiz et
url_analiz_et(url)

# Sürekli döngü
while True:
    print("\n")
    url = input("Kontrol etmek istediğiniz URL'i girin (çıkmak için 'q' yazın): ")
    
    # Çıkış kontrolü
    if url.lower() == 'q' or url.lower() == 'quit' or url.lower() == 'exit':
        print("\n Görüşürüz! Güvende kalın!")
        break
    
    # Boş girdi kontrolü
    if url.strip() == '':
        print(" Lütfen geçerli bir URL girin!")
        continue
    
    # URL'i analiz et
    url_analiz_et(url)
    print("\n" + "=" * 50)