import hashlib
import os
import sys


def hash_hesapla(dosya_yolu):
    md5 = hashlib.md5()
    sha1 = hashlib.sha1()
    sha256 = hashlib.sha256()

    with open(dosya_yolu, "rb") as dosya:
        while True:
            parca = dosya.read(4096)
            if not parca:
                break
            md5.update(parca)
            sha1.update(parca)
            sha256.update(parca)

    return {
        "MD5": md5.hexdigest(),
        "SHA1": sha1.hexdigest(),
        "SHA256": sha256.hexdigest()
    }


def main():
    if len(sys.argv) != 2:
        print("Kullanim: python3 hash_kontrol.py <dosya_yolu>")
        sys.exit(1)

    hedef_dosya = sys.argv[1]

    if not os.path.isfile(hedef_dosya):
        print(f"Hata: '{hedef_dosya}' dosyasi bulunamadi.")
        sys.exit(1)

    try:
        sonuclar = hash_hesapla(hedef_dosya)
    except OSError as hata:
        print(f"Hata: Dosya okunamadi ({hata}).")
        sys.exit(1)

    print(f"Dosya: {hedef_dosya}")
    for algoritma, deger in sonuclar.items():
        print(f"{algoritma}: {deger}")


if __name__ == "__main__":
    main()
