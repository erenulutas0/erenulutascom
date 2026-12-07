"""20 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-20"

INTRO = (
    "Bu hafta nginx kullanan herkes için tek madde: güncelle. Cloudflare’in nginx2root "
    "analizi aynı zamanda iyi bir ders: tek başına doğru görünen iki kontrol, birlikte bir "
    "bellek hatasına dönüşebiliyor."
)

DRAFTS = [
    {
        "url": "https://blog.cloudflare.com/nginx2root/",
        "slot": "cover",
        "title_tr": "nginx2root: HTTP/2 açık olmak yetiyor, şimdi patch zamanı",
        "difficulty": "ileri",
        "tags": ["security", "nginx", "CVE", "HTTP/2"],
        "summary": (
            "18 Kasım 2026’da F5 ve nginx.org on açık duyurdu. Xint ekibinin **nginx2root** "
            "adıyla yayımladığı beşi, kimliği doğrulanmamış bir saldırganın worker’ı çökertmesine "
            "ya da araştırmaya göre sunucuda komut çalıştırmasına izin veren bellek bozulması "
            "hataları. Xint ayrıca bu tutunma noktasını host’ta **root**’a çeviren bir Linux "
            "kernel hatası buldu (Docker container içinden de).\n\n"
            "En endişe vericisi **CVE-2026-123007**: yalnızca HTTP/2’nin açık olması yetiyor ve "
            "2015’teki 1.9.5’ten beri her sürümde var. Kod çalıştırma ASLR’ın aşılmasını "
            "gerektiriyor; Xint bellek adresi sızdırarak bunu gösterdi. Çözüm: nginx **1.30.7 ya "
            "da 1.31.9**’a (ya da dağıtımının düzeltilmiş paketine) geçip yeniden başlatmak. "
            "Cloudflare proxy’sinin arkasındaki origin’ler HTTP/2 ve HTTP/3 saldırılarından "
            "korunuyor, çünkü istemci bağlantısı edge’de sonlanıyor; resolver ve mail proxy "
            "açıkları ise yapılandırmaya bağlı ve proxy her şeyi korumuyor. Kernel tarafında "
            "18 Kasım itibarıyla düzeltme yoktu.\n\n"
            "**Hatanın anatomisi.** HTTP/2 flow control, sunucunun gönderebileceği veriyi bir "
            "pencereyle sınırlar. nginx istemciden `WINDOW_UPDATE` gelince üst sınırı doğru "
            "kontrol ediyor. Ama pencere ikinci bir yerde de büyüyor: stream iptal edilince "
            "kuyruktaki verinin kredisi geri ekleniyor ve orada sınır yok. Pencere tavanı "
            "aşınca, unsigned aritmetik taşıp ilk kontrolü etkisiz bırakıyor. Frame boyutunu "
            "hesaplayan kod ise aynı değeri signed olarak karşılaştırıyor ve devasa bir uzunluk "
            "`memcpy()`’ye ulaşıyor. Diğer dört hatanın dördü use-after-free: kodun bir kısmı "
            "başka bir kısmın hâlâ kullandığı nesneyi serbest bırakıyor."
        ),
        "key_points": [
            "nginx’i 1.30.7 / 1.31.9’a güncelle; sürüm dizgisi yanıltabilir, dağıtım yaması durumunu kontrol et.",
            "Bir değişkenin değiştiği her yolda aynı sınır uygulanmalı, yalnızca girişte değil.",
            "Signed ve unsigned karşılaştırmayı karıştırmak güvenlik açığına dönüşebilir.",
            "Container tek başına güvenlik sınırı değil: kernel ortaktır.",
            "Ön proxy koruması geçici bir kalkan; patch’in yerine geçmez.",
        ],
        "why_it_matters": (
            "nginx internetin büyük kısmının önünde duruyor. Bu olay hem acil bir bakım işi hem "
            "de invariant’ların tüm kod yollarında korunması gerektiğinin örneği."
        ),
        "for_you": (
            "Bugün `nginx -v` ve container imajlarını kontrol et; imajı güncel tabana çekip "
            "yeniden build et. Güncelleyene kadar mümkünse HTTP/2 ve HTTP/3’ü kapatmayı düşün. "
            "Kullanmadığın modülleri (mail proxy gibi) etkinleştirme. Kendi kodunda da sayaç ve "
            "kota alanlarına her yazma yolunda aynı sınır kontrolünü tek bir fonksiyonda uygula."
        ),
        "terms": [
            {"en": "use-after-free", "tr": "use-after-free", "definition": "Serbest bırakılmış belleğe sonradan erişilmesi."},
            {"en": "integer overflow", "tr": "integer overflow", "definition": "Bir sayının tipinin sınırını aşıp beklenmedik bir değere sarması."},
            {"en": "ASLR", "tr": "ASLR", "definition": "Bellek adreslerini rastgeleleştirerek exploit yazmayı zorlaştıran koruma."},
            {"en": "flow control", "tr": "flow control", "definition": "Alıcının kaldırabileceğinden fazla veri gönderilmesini engelleyen mekanizma."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
