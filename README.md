#  PHİSHİNG TESPİT SİSTEMİ

Phishing (oltalama) saldırılarını tespit etmek için geliştirilmiş Python tabanlı güvenlik aracı.

##  ÖZELLİKLER

-  URL yapı analizi
-  HTTPS güvenlik kontrolü
-  IP adresi tespiti
-  Şüpheli kelime taraması
-  Detaylı risk skoru hesaplama
-  Kullanıcı dostu arayüz

##  KURULUM

### GEREKSİNİMLER
- Python 3.8 veya üzeri

### ADIMLAR

1. Repoyu klonlayın:
```bash
git clone https://github.com/gulnihals/phishing-detector.git
cd phishing-detector
```

2. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

3. Programı çalıştırın:
```bash
python phishing_detector.py
```

##  KULLANIM

Programı çalıştırdıktan sonra kontrol etmek istediğiniz URL'i girin:
```
Kontrol etmek istediğiniz URL'i girin: https://örnek-site.com
```

Program URL'i analiz edip risk skorunu gösterecektir.

##  KONTROL EDİLEN ÖZELLİKLER

| Özellik | Risk Puanı |
|---------|------------|
| @ işareti | 20 |
| HTTPS eksikliği | 25 |
| IP adresi kullanımı | 30 |
| Aşırı tire kullanımı | 15 |
| Uzun URL | 10 |
| Şüpheli kelimeler | 10 |

**RİSK SEVİYELERİ:**
- 0-24:  Güvenli
- 25-49:  Şüpheli
- 50+:  Tehlikeli

##  ÖRNEK ÇIKTILAR

### GÜVENLİ SİTE
```
 Analiz ediliyor: https://www.google.com

 BULGULAR:
 Şüpheli özellik bulunamadı

 Şüphe Skoru: 0/100
 SONUÇ: Bu site güvenli görünüyor
```

### ŞÜPHELİ SİTE
```
 Analiz ediliyor: http://paypal-verify@192.168.1.1

 BULGULAR:
 URL'de @ işareti bulundu (çok şüpheli!)
 Güvenli HTTPS bağlantısı yok!
 URL'de IP adresi kullanılmış (çok şüpheli!)

 Şüphe Skoru: 75/100
 SONUÇ: Bu site muhtemelen PHİSHİNG!
```

##  GELECEK GELİŞTİRMELER

- [ ] Machine Learning entegrasyonu
- [ ] Domain yaşı kontrolü
- [ ] SSL sertifikası doğrulama
- [ ] Gerçek zamanlı tehdit veritabanı entegrasyonu
- [ ] Web arayüzü (Flask/Django)
- [ ] Toplu URL tarama özelliği

## KATKIDA BULUNMA

Katkılarınızı bekliyorum! Pull request göndermekten çekinmeyin.

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/YeniOzellik`)
3. Commit edin (`git commit -m 'Yeni özellik eklendi'`)
4. Push edin (`git push origin feature/YeniOzellik`)
5. Pull Request açın

##  LİSANS

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

##  UYARI

Bu araç eğitim amaçlıdır. %100 doğruluk garantisi vermez. Şüpheli sitelere girme konusunda her zaman dikkatli olun.

##  GELİŞTİRİCİ

**Gül Nihal Şimşek**
- GitHub: [@gulnihals](https://github.com/gulnihals)

##  Teşekkürler