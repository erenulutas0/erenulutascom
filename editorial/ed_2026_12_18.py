"""18 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-18"

INTRO = (
    "Bir sertifikanın geçerlilik başlangıcından 15 dakika önce yayınlanması, internet "
    "yönlendirmesinde ne yapar? RIPE NCC’nin RPKI olayını BGP verisinden okuyan bu yazı, "
    "‘güvenlik altyapısı da altyapıdır’ dersini somutlaştırıyor."
)

DRAFTS = [
    {
        "url": "https://blog.cloudflare.com/bgp-during-rpki-outage/",
        "slot": "cover",
        "title_tr": "Henüz geçerli olmayan sertifika: RPKI kesintisinde BGP’de ne görüldü",
        "difficulty": "ileri",
        "tags": ["networking", "BGP", "RPKI", "incident"],
        "summary": (
            "18 Kasım 2026’da RIPE NCC’nin RPKI trust anchor sertifikasının yenilenmesinde bir şeyler "
            "ters gitti. RIPE NCC, Avrupa, Orta Doğu ve Orta Asya’nın bir kısmının bölgesel "
            "internet kayıt kuruluşu. RPKI genelde yönlendirme güvenliği olarak düşünülür ama "
            "olay, internet yönlendirmesinin kararlılığı için ne kadar önemli hâle geldiğini "
            "gösterdi. Yazı (Cloudflare ve RIPE NCC mühendislerinin ortak yazısı) olayın BGP’de ne "
            "gösterdiğine bakıyor; olayın kendisi ayrı bir RIPE Labs yazısında anlatılıyor.\n\n"
            "**Zamanlama.** Sertifika 14:25:43 UTC’den itibaren geçerli olacak şekilde "
            "imzalanmıştı ama yayın sürecine 14:10:02’de girdi; yani relying party’lere geçerli "
            "olmadan 15 dakikaya kadar görünür kaldı. Relying party doğrulamaya, Trust Anchor "
            "Locator dosyasındaki adresten trust anchor sertifikasını indirerek başlar. Henüz "
            "geçerli olmayan bir sertifika indirildiğinde ne olacağı validator uygulamalarına "
            "göre farklılaştı.\n\n"
            "**BGP’de beklenenler.** RIPE CA altındaki ROA’larla kapsanan prefix’lerde iki "
            "şey bekleniyordu: önceden RPKI Invalid olan rotaların NotFound durumuna geçmesi ve "
            "önceden Valid olan rotaların NotFound’a geçmesi. Analiz için olay öncesi bir VRP "
            "anlık görüntüsü ve gün boyunca RIPE RIS verileri kullanıldı (gürültüyü azaltmak "
            "için yalnızca gün boyu kararlı BGP oturumları). Olay süresince, RFC 10097’yi henüz "
            "uygulamayan validator’lara güvenen ağlar için önceden Invalid sayılan bazı "
            "rotalar görünür hâle geldi: RIS route collector’larında binlerce ek Invalid prefix "
            "aniden görünür oldu. Yazının mesajı, validator çeşitliliğinin (farklı "
            "uygulamaların birlikte kullanılması) benzer olaylarda dayanıklılık sağlayabileceği. "
            "(Yazının devamındaki ayrıntılı ölçümleri okuyamadım; orijinale bak.)"
        ),
        "key_points": [
            "Bir güvenlik altyapısının arızası, güvenlik kaybı kadar yönlendirme kararlılığı sorunu da yaratır.",
            "Henüz geçerli olmayan sertifikaya farklı uygulamaların farklı davranması, uyumsuzluk üretir.",
            "Çeşitli validator uygulamaları kullanmak ortak bir hatanın etkisini azaltır.",
            "Sertifikayı geçerlilik başlangıcından önce yayınlamak (clock skew payı) tehlikeli olabilir.",
        ],
        "why_it_matters": (
            "Doğrulama sistemleri ‘açık’ ya da ‘kapalı’ düşebilir ve ikisinin de maliyeti var. Bu "
            "olay, güven zincirinin zamanlama ayrıntılarının neden önemli olduğunu gösteriyor."
        ),
        "for_you": (
            "Sertifika ve token yenilemelerinde geçerlilik başlangıcını (`notBefore`) yayından "
            "önce değil sonra ayarla, ya da tüketicilerin küçük bir saat farkını (`clockSkew`) "
            "tolere ettiğinden emin ol. Yenileme akışını bir staging ortamında gerçek "
            "tüketicilerle denemeden canlıya alma."
        ),
        "terms": [
            {"en": "RPKI", "tr": "RPKI", "definition": "Internet yönlendirme duyurularının yetkili sahipten geldiğini doğrulayan kriptografik altyapı."},
            {"en": "trust anchor", "tr": "trust anchor", "definition": "Bir güven zincirinin, doğrulanmadan baştan güvenilen başlangıç sertifikası."},
            {"en": "BGP", "tr": "BGP", "definition": "İnternet ağları arasında yönlendirme bilgisini paylaşan protokol."},
            {"en": "relying party", "tr": "relying party", "definition": "RPKI verisini indirip doğrulayan ve router’lara ileten sistem."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
