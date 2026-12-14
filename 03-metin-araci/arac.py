import argparse
import os
import sys
from google import genai
from google.genai import types

def main():
    parser = argparse.ArgumentParser(
        description="Cilt bakım ürünlerinin içerik listesini anlaşılır Türkçe açıklamalara dönüştürür."
    )
    parser.add_argument("dosya", help="İçerik listesinin bulunduğu .txt dosyasının yolu")
    parser.add_argument(
        "-t", "--temperature",
        type=float,
        default=0.3,
        help="Modelin yaratıcılık seviyesi (0.0 ile 1.0 arası, varsayılan: 0.3)"
    )
    args = parser.parse_args()

    if not os.path.exists(args.dosya):
        print(f"Hata: '{args.dosya}' dosyası bulunamadı.")
        sys.exit(1)

    with open(args.dosya, "r", encoding="utf-8") as f:
        icerik_listesi = f.read().strip()

    if not icerik_listesi:
        print("Uyarı: Gönderdiğiniz dosya boş. Lütfen içine bir ürün içerik listesi ekleyin.")
        sys.exit(1)

    client = genai.Client()

    prompt = f"""Sen kozmetik formülasyonu ve cilt bakımı içerikleri (INCI) konusunda uzman, tüketici dostu bir asistansın.
Aşağıdaki ürün içerik listesini kimya uzmanı olmayan bir kullanıcının kolayca anlayabileceği sade ve güvenilir bir Türkçe ile analiz et.

Yanıtını tam olarak şu 4 bölüm halinde düzenle:

1. **Hızlı Özet (Kimler İçin Uygun?)**
   - Ürünün ana amacını (nemlendirme, bariyer onarımı, leke/akne bakımı, güneş koruması vb.) 2 cümlede özetle.
   - Hangi cilt tipleri için uygun olduğunu ve kimlerin dikkatli olması gerektiğini belirt.

2. **Öne Çıkan Ana Aktifler (Yüksek Oranlı ve Etkili Maddeler)**
   - Listenin üst sıralarında yer alan (konsantrasyonu yüksek) ve ürüne asıl etkisini veren içerikleri açıkla.

3. **Yardımcı ve Koruyucu İçerikler**
   - Nem tutucular, kıvam vericiler, koruyucular ve parfüm/esans gibi yardımcı maddeleri kısaca gruplayarak özetle.
   - Her madde için: **Ne işe yarar?** ve **Hassas ciltler için not** bilgisini mutlaka ekle.

4. **Kullanım ve Birlikte Kullanım (Çakışma) Uyarısı**
   - Güneş kremi gerektirip gerektirmediğini ve başka aktiflerle (retinol, asitler, C vitamini vb.) aynı rutinde kullanırken dikkat edilmesi gereken bir durum varsa kısaca yaz.

İçerik Listesi:
{icerik_listesi}
"""

    modeller = ["gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-3-flash-preview"]
    sonuc = None

    print(f"'{args.dosya}' analiz ediliyor (temperature={args.temperature})...")

    for model_adi in modeller:
        try:
            response = client.models.generate_content(
                model=model_adi,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=args.temperature
                )
            )
            sonuc = response.text
            print(f"Kullanılan model: {model_adi}")
            break
        except Exception as e:
            print(f"'{model_adi}' şu an yanıt veremedi, yedek modele geçiliyor...")

    if sonuc is None:
        print("Hata: Şu an tüm modeller yoğun, lütfen biraz sonra tekrar deneyin.")
        sys.exit(1)

    dosya_adi, _ = os.path.splitext(args.dosya)
    cikti_dosyasi = f"{dosya_adi}_aciklama.txt"

    with open(cikti_dosyasi, "w", encoding="utf-8") as f:
        f.write(sonuc)

    print(f"Tamamlandı! Sonuç '{cikti_dosyasi}' dosyasına kaydedildi.")

if __name__ == "__main__":
    main()