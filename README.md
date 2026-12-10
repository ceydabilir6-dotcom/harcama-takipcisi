# Harcama Takipçisi

Programlamaya Giriş dersi için hazırladığım, terminalde çalışan basit bir Python harcama takip uygulaması.

## Ne yapar?

- Harcama ekler (açıklama, kategori, tutar). Tarih otomatik olarak bugünün tarihi yazılır.
- Kategoriler hazırdır: Yemek, Ulaşım, Fatura, Eğitim, Eğlence, Diğer.
- Harcamaları numaralı liste olarak gösterir.
- Harcama siler.
- Kategoriye göre toplamları ve genel toplamı gösterir (özet).
- Verileri `harcamalar.json` dosyasına kaydeder. Program kapanıp açılınca kayıtlar korunur.
- Hatalı girişleri kontrol eder: boş açıklama, sayı olmayan tutar, geçersiz numara. Tutar `125,50` veya `125.50` biçiminde girilebilir.

## Nasıl çalışır?

Python 3 yüklü olmalıdır. Başka bir kütüphane gerekmez.

```
python harcama.py
```

Program bir menü gösterir. Numarayı yazıp Enter'a basarak işlem seçilir:

1. Ekle
2. Listele
3. Sil
4. Özet
5. Çıkış

İlk çalıştırmada `harcamalar.json` dosyası yoktur. Program ilk harcama eklendiğinde dosyayı kendisi oluşturur.

## Örnek kullanım

```
--- HARCAMA TAKİP ---
1) Ekle  2) Listele  3) Sil  4) Özet  5) Çıkış
Seçiminiz: 1
Açıklama: Öğle yemeği
1 - Yemek
2 - Ulaşım
3 - Fatura
4 - Eğitim
5 - Eğlence
6 - Diğer
Kategori numarası: 1
Tutar (TL): 125,50
Harcama eklendi.
```

## Kodun yapısı

- `yukle` / `kaydet`: JSON dosyasından okur ve dosyaya yazar. Dosya yoksa boş liste döndürür, dosya bozuksa hata mesajı verip programı durdurur.
- `tutar_al`: geçerli bir tutar girilene kadar sorar (sıfırdan büyük olmalı).
- `numara_al`: 1 ile verilen üst sınır arasında bir sayı girilene kadar sorar.
- `ekle`: açıklama, kategori ve tutarı alıp listeye ekler, dosyaya kaydeder.
- `listele`: harcamaları numaralı olarak yazdırır.
- `sil`: numarası girilen harcamayı listeden çıkarır ve dosyaya kaydeder.
- `ozet`: sözlük kullanarak her kategorinin toplamını ve genel toplamı hesaplar.
- `menu`: menüyü bir `while` döngüsüyle çalıştırır.

## Kayıt biçimi

Her harcama `harcamalar.json` içinde şu alanlarla tutulur:

```json
{
    "aciklama": "Öğle yemeği",
    "kategori": "Yemek",
    "tutar": 125.5,
    "tarih": "2026-12-11"
}
```

## Kullanılan yapay zeka araçları

Bu projede **Claude** (Anthropic) kullandım. Proje fikrini seçmek, kodun ilk halini yazdırmak, kodu kontrol ettirmek, README hazırlamak ve GitHub'a nasıl yükleyeceğimi öğrenmek için yardım aldım. Kodu inceledim ve her fonksiyonun ne yaptığını öğrendim.
