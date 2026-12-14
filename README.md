# Cilt Bakım İçerik (INCI) Analiz Aracı

Bu araç, cilt bakımına meraklı ama kimya uzmanı olmayan kullanıcılar için ürünlerin INCI içerik listelerini anlaşılır, sade Türkçe açıklamalara ve kullanım uyarılarına dönüştürür.

## Nasıl Kullanılır?

1. Python ortamınızda `google-genai` kütüphanesinin kurulu olduğundan emin olun:
   ```bash
   pip install google-genai
   ```
2. Google AI Studio'dan aldığınız API anahtarını ortam değişkeni olarak tanımlayın:
   ```cmd
   set GEMINI_API_KEY=API_ANAHTARINIZ
   ```
3. Analiz etmek istediğiniz içerik listesinin bulunduğu `.txt` dosyasını belirterek aracı çalıştırın:
   ```cmd
   python arac.py ornekler\ornek1.txt
   ```
4. İsteğe bağlı olarak `-t` parametresiyle yaratıcılık seviyesini (`temperature`, varsayılan `0.3`) ayarlayabilirsiniz:
   ```cmd
   python arac.py ornekler\ornek4.txt -t 0.5
   ```
5. Sonuç, girdi dosyasıyla aynı klasöre `_aciklama.txt` ekiyle kaydedilir (ör. `ornekler\ornek1_aciklama.txt`).

---

## Örnek Çıktılar

### Örnek 1: Gözenek ve Akne Karşıtı Serum (`ornekler/ornek1.txt`)

**Girdi:**
```text
Aqua, Niacinamide, Glycerin, Salicylic Acid, Panthenol, Zinc PCA, Phenoxyethanol, Ethylhexylglycerin, Parfum
```

**Çıktı:**

Merhaba! Cildiniz için en doğru ve bilinçli bakımı seçmenize yardımcı olmak için buradayım. İncelemenizi istediğiniz ürünün içerik listesini (INCI) kimya terimlerinden arındırarak, tamamen tüketici dostu bir dille 4 adımda analiz ettim:

### 1. Hızlı Özet (Kimler İçin Uygun?)
Bu ürün; gözenekleri derinlemesine temizlemeye, fazla yağı dengelemeye ve cilt tonunu eşitlemeye odaklanan, çok yönlü bir **akne ve leke karşıtı bakım serumu/toniğidir**. Özellikle karma, yağlı ve akneye/siyah noktaya eğilimli ciltler için biçilmiş kaftandır; ancak hassas ciltlerin salisilik asit oranı nedeniyle ürünü yavaşça rutine dahil etmesi önerilir.

### 2. Öne Çıkan Ana Aktifler (Yüksek Oranlı ve Etkili Maddeler)
Listenin başında (su ve gliserinden hemen sonra) yer alan, ürünün asıl kahramanı olan maddeler şunlardır:
*   **Niacinamide (B3 Vitamini):** Cilt bariyerini güçlendirir, leke görünümünü azaltır, gözenekleri sıkılaştırır ve sebum üretimini dengeler.
*   **Salicylic Acid (BHA Asidi):** Yağda çözünen bir asittir. Gözeneklerin en derinine inerek tıkanıklıkları (siyah nokta ve sivilceleri) çözer, ölü deriyi nazikçe soyar.
*   **Zinc PCA (Çinko):** Yağ salgısını kontrol altına alırken, cildin yatışmasına ve yenilenmesine yardımcı olur; özellikle akneli ciltler için harika bir destektir.
*   **Panthenol (B5 Vitamini):** Cildi derinlemesine nemlendirir, yatıştırır ve asitlerin olası kurutucu etkisine karşı cildi korur.

### 3. Yardımcı ve Koruyucu İçerikler
Bu gruptaki maddeler, ürünün formülünü dengede tutmak, cilde nem vermek ve güvenle kullanmanızı sağlamak için eklenmiştir:

*   **Aqua (Su):** 
    *   **Ne işe yarar?** Ürünün ana taşıyıcı bazı ve çözücüsüdür.
    *   **Hassas ciltler için not:** Tamamen zararsızdır.
*   **Glycerin (Gliserin):** 
    *   **Ne işe yarar?** Güçlü bir nem çekicidir; havadaki nemi cilde hapsederek gün boyu yumuşak kalmasını sağlar.
    *   **Hassas ciltler için not:** Çok güvenlidir, hassas ciltler tarafından çok iyi tolere edilir.
*   **Phenoxyethanol & Ethylhexylglycerin:** 
    *   **Ne işe yarar?** Ürünün içinde bakteri, küf ve mantar üremesini engelleyen koruyucu ikilidir (konservan).
    *   **Hassas ciltler için not:** Genellikle güvenlidir ancak çok reaktif, aşırı hassas ciltlerde nadiren hafif bir batma hissi yaratabilir.
*   **Parfum (Parfüm):** 
    *   **Ne işe yarar?** Ürüne hoş bir koku vererek kullanım deneyimini artırır.
    *   **Hassas ciltler için not:** Hassas, egzamalı veya rosasea (gül hastalığı) olan ciltlerde tahrişe veya kızarıklığa yol açabilir. Bu tip ciltlerin dikkatli olması önerilir.

### 4. Kullanım ve Birlikte Kullanım (Çakışma) Uyarısı
*   **Güneş Kremi Şart mı?:** **Kesinlikle evet.** İçeriğindeki Salisilik Asit cildin üst katmanını yenilediği için cildinizi güneş ışınlarına karşı daha hassas hale getirir. Gündüz rutini kullanımında mutlaka güneş kremi uygulanmalıdır.
*   **Birlikte Kullanım (Çakışma) Uyarısı:** 
    *   Ürünün içinde aktif asit (Salisilik Asit) bulunduğu için, aynı rutinde **Retinol** veya güçlü **C Vitamini** gibi diğer tahriş edici aktiflerle üst üste kullanmaktan kaçının (cildiniz çok alışkın değilse soyulma ve kızarıklık yapabilir).
    *   Gündüz bu ürünü kullanıyorsanız, akşam rutininizde Retinol tercih edebilir veya bu asidi gün aşırı (haftada 2-3 kez) kullanarak cildinizi alıştırabilirsiniz.

---

### Örnek 2: Kimyasal Peeling Asit Solüsyonu (`ornekler/ornek4.txt`)

**Girdi:**
```text
Aqua, Glycolic Acid, Lactic Acid, Mandelic Acid, Sodium Hydroxide, Propanediol, Aloe Barbadensis Leaf Juice, Sodium Hyaluronate Crosspolymer, Panthenol, Tasmania Lanceolata Fruit/Leaf Extract, Trisodium Ethylenediamine Disuccinate, Phenoxyethanol, Ethylhexylglycerin
```

**Çıktı:**

Merhaba! Cilt bakım yolculuğunda kafanı karıştıran içerikleri anlaşılır kılmak için buradayım. İncelemeni istediğin bu formülasyon, profesyonel bir **kimyasal peeling serumu** (AHA peeling) gibi görünüyor. 

İşte bu ürünün detaylı, sade ve güvenilir analizi:

1. **Hızlı Özet (Kimler İçin Uygun?)**
   Bu ürün, içerdiği üç farklı meyve asidi sayesinde cildin üst katmanını nazikçe soyarak ölü hücrelerden arındırmayı, gözenekleri temizlemeyi ve daha parlak, pürüzsüz bir cilt tonu elde etmeyi amaçlayan güçlü bir bakım serumudur. Normal, karma ve yağlı ciltler için uygundur; ancak hassas, kızarıklığa eğilimli veya cilt bariyeri hasarlı kişilerin ve retinole/asitlere yeni başlayanların çok dikkatli olması, ürünü seyreltik veya çok seyrek aralıklarla denemesi gerekir.

2. **Öne Çıkan Ana Aktifler (Yüksek Oranlı ve Etkili Maddeler)**
   *   **Glycolic Acid (Glikolik Asit):** Molekül boyutu en küçük olan AHA asididir. Derine nüfuz ederek hücre yenilenmesini hızlandırır, leke görünümü ve ince çizgilerle savaşır, cilde anında parlaklık verir.
   *   **Lactic Acid (Laktik Asit):** Sütten elde edilen bir AHA asididir. Glikolik aside göre daha naziktir; cildi ölü hücrelerden arındırırken aynı zamanda nem tutma kapasitesini artırır.
   *   **Mandelic Acid (Mandelik Asit):** Acı bademden elde edilen en büyük moleküllü AHA'dır. Çok yavaş emildiği için cildi en az irrite eden asittir, özellikle hassas ciltlerde leke ve akne bakımında çok etkilidir.
   *   **Aloe Barbadensis Leaf Juice (Aloe Vera Suyu):** Asitlerin cildi tahriş etme potansiyelini dengelemek ve yatıştırmak için formülün üst sıralarında yer alan doğal bir öz.

3. **Yardımcı ve Koruyucu İçerikler**
   *   **Aqua & Propanediol (Su ve Çözücü/Nem Tutucu):**
       *   *Ne işe yarar?:* Ürünün bazını oluşturur ve aktif maddelerin cilde taşınmasını sağlar. Propanediol ayrıca cildin nem tutmasına yardımcı olur.
       *   *Hassas ciltler için not:* Güvenlidir, tahriş etmez.
   *   **Sodium Hydroxide (Sodyum Hidroksit):**
       *   *Ne işe yarar?:* Ürünün pH dengesini (asitlik derecesini) cilde zarar vermeyecek seviyeye ayarlamak için kullanılır.
       *   *Hassas ciltler için not:* Cilde sürülen oranda güvenlidir, sadece formülün dengesini sağlar.
   *   **Sodium Hyaluronate Crosspolymer & Panthenol (Hyaluronik Asit Türevi ve B5 Vitamini):**
       *   *Ne işe yarar?:* Cilde yoğun nem hapseder ve asitlerin kurutucu etkisine karşı cildin su bariyerini destekler. Panthenol ise cildi yatıştırır ve onarır.
       *   *Hassas ciltler için not:* Hassas ciltler için çok dostu, yatıştırıcı içeriklerdir.
   *   **Tasmania Lanceolata Fruit/Leaf Extract (Tazmanya Biberi Özü):**
       *   *Ne işe yarar?:* Güçlü asitlerin ciltte yarattığı batma, kızarıklık ve anlık hassasiyeti hızla dindirmek için kullanılan özel bir bitki özüdür (özellikle bu tip seruma rengini ve yatıştırıcı gücünü verir).
       *   *Hassas ciltler için not:* Hassasiyeti azaltmaya yardımcı olduğu için hassas ciltler açısından olumludur.
   *   **Trisodium Ethylenediamine Disuccinate (Şelatlayıcı Madde):**
       *   *Ne işe yarar?:* Ürünün içindeki suyun kalitesini dengeleyerek raf ömrünü ve etkinliğini korur.
       *   *Hassas ciltler için not:* Cilde doğrudan bir etkisi yoktur, güvenlidir.
   *   **Phenoxyethanol & Ethylhexylglycerin (Koruyucular):**
       *   *Ne işe yarar?:* Üründe bakteri, küf ve mantar üremesini engeller, güvenle kullanmanı sağlar.
       *   *Hassas ciltler için not:* Genişletilmiş koruyucu sistemleridir; çok nadiren aşırı hassas ciltlerde hafif bir karıncalanma yapabilir ama genel olarak güvenlidir.

4. **Kullanım ve Birlikte Kullanım (Çakışma) Uyarısı**
   *   **Güneş Kremi Şart mı?:** **Kesinlikle evet!** Bu ürün yüksek oranda AHA (meyve asidi) içerdiği için cildin güneşe karşı hassasiyetini artırır. Gündüzleri mutlaka en az SPF 30 güneş kremi kullanmalısın, aksi takdirde lekelenme riskin artar.
   *   **Birlikte Kullanım (Çakışma) Uyarısı:** Bu serum zaten başlı başına güçlü bir kimyasal soyucudur. Aynı rutinde veya aynı gün içinde **Retinol, C Vitamini, BHA (Salisilik Asit) veya diğer saf asitlerle** kesinlikle üst üste kullanma. Bu durum cilt bariyerini çökertebilir, şiddetli kızarıklık ve soyulmaya yol açabilir. Asit günlerinde sadece nazik bir temizleyici, bu serum ve ardından yoğun bir nemlendirici kullanman en güvenlisidir.

---

## Ne Öğrendim?

1. Python'da `argparse` kütüphanesi kullanarak terminalden dosya yolu ve opsiyonel parametreler (`-t`) alan düzenli bir komut satırı aracı geliştirmeyi öğrendim.
2. Türkçe karakterlerin (ş, ğ, ı) bozulmaması için dosya okuma ve yazma işlemlerinde `encoding="utf-8"` parametresinin kritik olduğunu deneyimledim.
3. `temperature` testlerinde `0` değerinin kısa ve öz, `0.5` değerinin resmi-samimi arası dengeli, `1.0` değerinin ise oldukça samimi ve benzetmeli yanıtlar ürettiğini gözlemledim.
4. İlk ürün çıktılarından sonra prompta çakışma uyarıları ve başlıklar ekleyince yapay zekânın çok daha düzenli ve işe yarar analizler yaptığını gördüm.
5. Dosya okunduktan sonra `if not icerik_listesi:` kontrolü ekleyerek boş dosya verildiğinde boşa API isteği atılmasını engellemeyi ve programı güvenli şekilde durdurmayı öğrendim.
