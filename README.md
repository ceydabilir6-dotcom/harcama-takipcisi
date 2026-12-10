# Harcama Takipçisi

Programlamaya Giriş dersi için hazırladığım, günlük harcamaları kaydeden ve kategorilere göre ne kadar harcandığını gösteren bir Windows masaüstü uygulaması. Arayüz Türkçedir ve tutarlar TL cinsinden gösterilir.

## Ne yapar?

- Harcama ekler (açıklama, kategori, tutar). Hazır kategorilerden seçilebilir veya yeni kategori yazılabilir.
- Toplam harcamayı, harcama sayısını ve kategori sayısını kartlarda gösterir.
- Her kategorinin toplamını ve genel toplamdaki payını **Kategori dağılımı** bölümünde çubuklarla gösterir.
- Seçilen harcamayı onay alarak siler.
- Eski `harcamalar.json` dosyalarını **JSON içe aktar** düğmesiyle mevcut listeye ekler.
- Verileri otomatik kaydeder, program kapanıp açılınca kayıtlar korunur.

## Nasıl çalıştırılır?

Windows'ta Tkinter içeren Python 3.8 veya üzeri kurulu olmalı. Başka bir kütüphane gerekmez.

1. Bu sayfadaki [harcama.py](./harcama.py) dosyasını aç ve **Download raw file** simgesiyle indir.
2. Komut satırında dosyanın bulunduğu klasörde şunu çalıştır:

   ```
   python harcama.py
   ```

   Dosyaya çift tıklayarak da açabilirsin. Bu durumda arkada bir komut penceresi de açılır, uygulamayı kullanırken o pencereyi kapatma.

## Kullanım

- Açıklamayı, kategoriyi ve tutarı girip **Harcama ekle** düğmesine bas veya Enter'a bas. Tutarı `125,50` biçiminde girebilirsin.
- Bir kaydı silmek için **Harcama geçmişi** tablosundan kaydı seç, **Seçileni sil** düğmesine bas (veya Delete tuşunu kullan) ve işlemi onayla.
- İçe aktarma, seçilen dosyadaki kayıtları mevcut listeye ekler. Aynı dosyayı tekrar aktarırsan kayıtlar tekrar eklenir.

## Kayıtlar nerede tutulur?

Harcamalar `%LOCALAPPDATA%\HarcamaTakipcisi\harcamalar.json` dosyasına kaydedilir. Yedek almak için bu dosyanın bir kopyasını saklayabilirsin. Silme işlemi kaydı dosyadan kaldırır, uygulama ayrı bir işlem günlüğü tutmaz.

## Kodun yapısı

- `amount`, `parse_amount`: tutarı kontrol eder ve `Decimal` sayısına çevirir (para hesabında yuvarlama hatası olmasın diye)
- `money`: tutarı `1.234,50 TL` biçiminde yazar
- `read_records`, `save_records`: JSON dosyasından okur ve dosyaya güvenli şekilde yazar (önce geçici dosyaya yazıp sonra değiştirir)
- `summarize`: sözlük kullanarak her kategorinin toplamını hesaplar
- `App` sınıfı: pencereyi kurar, harcama ekleme, silme ve içe aktarma işlemlerini yönetir
- `main`: uygulamanın iki kez açılmasını engeller ve pencereyi başlatır

## Kullanılan yapay zeka araçları

Bu projede **Claude** (Anthropic) kullandım. Proje fikrini seçmek, kodun ilk halini yazdırmak, uygulamayı terminalden Tkinter masaüstü arayüzüne taşımak, GitHub'a nasıl yükleyeceğimi öğrenmek ve README'nin kodla uyuşup uyuşmadığını kontrol etmek için yardım aldım. Kodu çalıştırıp inceledim ve her fonksiyonun ne yaptığını öğrendim.
