# Harcama Takipçisi

Harcama Takipçisi, günlük harcamalarını kaydedebileceğin ve kategorilere göre ne kadar harcadığını görebileceğin bir Windows masaüstü uygulamasıdır. Arayüz Türkçedir ve tutarlar TL cinsinden gösterilir.

## İndir ve çalıştır

Windows'ta Tkinter içeren Python 3.8 veya üzeri kurulu olmalı.

1. GitHub’da [harcama.pyw](./harcama.pyw) dosyasını aç.
2. Sağ üstteki **Download raw file** simgesine tıklayarak dosyayı indir.
3. İndirilen `harcama.pyw` dosyasına çift tıkla. Harcama Takipçisi komut penceresi açmadan çalışır.

Dosya başka bir uygulamayla açılıyorsa sağ tıkla, **Birlikte aç** menüsünden Python’un `pythonw.exe` çalıştırıcısını seç.

## Kullanım

- Açıklamayı, kategoriyi ve tutarı girip **Harcama ekle** düğmesine bas. Hazır kategorilerden birini seçebilir veya kendi kategorini yazabilirsin. Tutarı `125,50` biçiminde girebilirsin.
- Üstteki kartlarda toplam harcamayı, kayıt sayısını ve kategori sayısını görebilirsin. **Kategori dağılımı** bölümü her kategorinin toplamını ve genel toplam içindeki payını gösterir.
- Bir kaydı silmek için **Harcama geçmişi** bölümünden kaydı seç, **Seçileni sil** düğmesine bas ve işlemi onayla.
- Eski Python sürümünden kalan `harcamalar.json` dosyanı taşımak için **JSON içe aktar** düğmesini kullan. İçe aktarma, seçtiğin dosyadaki kayıtları mevcut listeye ekler. Aynı dosyayı tekrar aktarırsan kayıtlar tekrar eklenir.

## Kayıtlar nerede tutulur?

Harcamalar bilgisayarında otomatik olarak `%LOCALAPPDATA%\HarcamaTakipcisi\harcamalar.json` dosyasına kaydedilir. Yedek almak için bu dosyanın bir kopyasını saklayabilirsin. Silme işlemi ilgili kaydı dosyadan kaldırır ve uygulama ayrı bir işlem günlüğü tutmaz.

## Kaynak kod

Uygulama Python ve Tkinter ile yazılmıştır. Arayüz ve kayıt işlemleri [harcama.pyw](./harcama.pyw) dosyasındadır.
