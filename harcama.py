import json

DOSYA = "harcamalar.json"


def harcamalari_yukle():
    """Dosyadan harcamaları okur. Dosya yoksa boş liste döner."""
    try:
        with open(DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def harcamalari_kaydet(harcamalar):
    """Harcama listesini dosyaya yazar."""
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(harcamalar, f, ensure_ascii=False, indent=2)


def harcama_ekle(harcamalar):
    """Kullanıcıdan bilgi alıp yeni harcama ekler."""
    aciklama = input("Açıklama: ").strip()
    kategori = input("Kategori (yemek, ulaşım, fatura...): ").strip().lower()

    try:
        tutar = float(input("Tutar (TL): ").replace(",", "."))
    except ValueError:
        print("Geçersiz tutar!")
        return

    if tutar <= 0:
        print("Tutar sıfırdan büyük olmalı!")
        return

    harcamalar.append({"aciklama": aciklama, "kategori": kategori, "tutar": tutar})
    harcamalari_kaydet(harcamalar)
    print("Harcama eklendi.")


def harcamalari_listele(harcamalar):
    """Tüm harcamaları numarasıyla listeler."""
    if not harcamalar:
        print("Henüz harcama yok.")
        return

    for sira, h in enumerate(harcamalar, start=1):
        print(f"{sira}. {h['aciklama']} ({h['kategori']}) - {h['tutar']:.2f} TL")


def toplam_hesapla(harcamalar):
    """Tüm harcamaların toplamını döndürür."""
    toplam = 0
    for h in harcamalar:
        toplam += h["tutar"]
    return toplam


def kategori_toplamlari(harcamalar):
    """Her kategori için toplam tutarı sözlük olarak döndürür."""
    toplamlar = {}
    for h in harcamalar:
        kategori = h["kategori"]
        toplamlar[kategori] = toplamlar.get(kategori, 0) + h["tutar"]
    return toplamlar


def rapor_goster(harcamalar):
    """Kategoriye göre özet rapor yazdırır."""
    if not harcamalar:
        print("Henüz harcama yok.")
        return

    print("\n--- Kategori Raporu ---")
    for kategori, tutar in kategori_toplamlari(harcamalar).items():
        print(f"{kategori}: {tutar:.2f} TL")
    print(f"Genel toplam: {toplam_hesapla(harcamalar):.2f} TL")


def harcama_sil(harcamalar):
    """Numarası girilen harcamayı siler."""
    harcamalari_listele(harcamalar)
    if not harcamalar:
        return

    try:
        sira = int(input("Silinecek harcamanın numarası: "))
    except ValueError:
        print("Geçersiz numara!")
        return

    if 1 <= sira <= len(harcamalar):
        silinen = harcamalar.pop(sira - 1)
        harcamalari_kaydet(harcamalar)
        print(f"'{silinen['aciklama']}' silindi.")
    else:
        print("Böyle bir numara yok.")


def menu_goster():
    print("\n=== Harcama Takipçisi ===")
    print("1. Harcama ekle")
    print("2. Harcamaları listele")
    print("3. Kategori raporu")
    print("4. Harcama sil")
    print("5. Çıkış")


def main():
    harcamalar = harcamalari_yukle()

    while True:
        menu_goster()
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            harcama_ekle(harcamalar)
        elif secim == "2":
            harcamalari_listele(harcamalar)
        elif secim == "3":
            rapor_goster(harcamalar)
        elif secim == "4":
            harcama_sil(harcamalar)
        elif secim == "5":
            print("Görüşmek üzere!")
            break
        else:
            print("Geçersiz seçim, tekrar deneyin.")


if __name__ == "__main__":
    main()

