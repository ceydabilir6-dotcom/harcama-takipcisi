# Harcama Takipçisi

Programlamaya Giriş dersi için hazırladığım, terminalde çalışan basit bir Python harcama takip uygulaması.

## Ne yapar?

- Harcama ekler (açıklama, kategori, tutar)
- Harcamaları numaralı liste olarak gösterir
- Kategoriye göre toplamları ve genel toplamı raporlar
- Harcama siler
- Verileri `harcamalar.json` dosyasına kaydeder, program kapanıp açılınca kayıtlar korunur

## Nasıl çalışır?

Python 3 yüklü olmalı. Başka bir kütüphane gerekmez.

    python harcama.py

Program bir menü gösterir. Numarayı yazıp Enter'a basarak işlem seçilir:

1. Harcama ekle
2. Harcamaları listele
3. Kategori raporu
4. Harcama sil
5. Çıkış

## Kodun yapısı

- `harcamalari_yukle` / `harcamalari_kaydet`: JSON dosyasından okur ve dosyaya yazar
- `harcama_ekle`: kullanıcıdan bilgi alır, tutarı kontrol eder, listeye ekler
- `harcamalari_listele`: harcamaları yazdırır
- `toplam_hesapla`: tüm harcamaların toplamını döndürür
- `kategori_toplamlari`: sözlük kullanarak her kategorinin toplamını hesaplar
- `rapor_goster`: kategori raporunu yazdırır
- `harcama_sil`: numarası girilen harcamayı siler
- `main`: menüyü bir `while` döngüsüyle çalıştırır

## Kullanılan yapay zeka araçları

Bu projede **Claude** (Anthropic) kullandım. Proje fikrini seçmek, kodun ilk halini yazdırmak ve GitHub'a nasıl yükleyeceğimi öğrenmek için yardım aldım. Kodu çalıştırıp inceledim ve her fonksiyonun ne yaptığını öğrendim.
