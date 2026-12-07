"""2 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-02"

INTRO = (
    "‘Self-healing network’ pazarlama cümlesi gibi duyulabilir. Google’ın yazısı altındaki "
    "somut ilkeleri anlatıyor: plane’leri ayır, üstteki çökünce alttaki son bilinen iyi "
    "durumla devam etsin, blast radius’u böl."
)

DRAFTS = [
    {
        "url": "https://cloud.google.com/blog/products/networking/inside-googles-self-healing-global-network-for-the-ai-era/",
        "slot": "cover",
        "title_tr": "Control plane çökse de trafik aksın: Google’ın self-healing ağının ilkeleri",
        "difficulty": "orta",
        "tags": ["networking", "reliability", "architecture", "SRE"],
        "summary": (
            "Google Cloud, backbone ağının arıza ve yavaşlamalarda kendini nasıl toparladığını "
            "anlatıyor. Temel, paket gönderilmeden önce başlıyor: birden çok bağımsız fiber yolu "
            "ve yıllar öncesinden yapılan kapasite tahmini. Değişiklikler yalıtılmış failure "
            "domain’lerde aşamalı yayılıyor, anomali görülünce otomatik duruyor ya da geri "
            "alınıyor; planlı bakımda önce trafik boşaltılıp kalan yolların kapasitesi "
            "doğrulanıyor (**drain and verify**).\n\n"
            "**Plane isolation.** Niyetin tanımlandığı **management plane** bozulursa yalnızca "
            "yeni değişiklik yapılamıyor. Niyeti ağ talimatına çeviren **control plane** "
            "bölgesel olarak dağıtık. Paketleri ileten **data plane** üst katman sorunlarında "
            "**fail-static** moduna geçip son bilinen iyi yapılandırmayla çalışmayı sürdürüyor.\n\n"
            "**Hızlı toparlanma.** Klasik routing protokolleri kablo kopunca yeni yolda yavaş "
            "anlaşır. Google’ın host tabanlı **Protective ReRoute** tekniği arızayı host’ta "
            "algılayıp paralel sağlıklı yola yönlendiriyor; Google, yavaş convergence kaynaklı "
            "kesintiyi yüzde 84’e kadar azalttığını söylüyor. **Bandwidth Enforcer** ise bant "
            "genişliğini trafik ortak WAN’a girmeden, kaynak host’ta paylaştırarak noisy "
            "neighbor’ları sınırlıyor.\n\n"
            "**Blast radius.** Ağ, her biri kendi control, data ve management plane’ine sahip "
            "shard’lara ve bölgelere ayrılmış; dört üreticinin router’ı kendi sistemleriyle "
            "birlikte kullanılıyor ki tek bir yazılım hatası tüm ağı vurmasın."
        ),
        "key_points": [
            "Control plane’in bozulması data plane’i durdurmamalı: fail-static.",
            "Bakımdan önce boşalt ve kalan kapasiteyi doğrula.",
            "Toparlanmayı merkezi güncellemeyi beklemeden uçta yapmak süreyi kısaltır.",
            "Shard ve bölge yalıtımı, hatanın yayılacağı alanı küçültür.",
            "Tek tip donanım ve yazılım, ortak bir hata kaynağıdır.",
        ],
        "why_it_matters": (
            "Bu ilkeler ağa özgü değil: konfigürasyon servisi, feature flag sistemi ya da auth "
            "sunucusu olan her mimaride ‘o çökerse ne olur’ sorusunun cevabı."
        ),
        "for_you": (
            "Uygulamanın çalışırken bağlı olduğu config ya da feature flag servisini düşün: "
            "ulaşılamazsa açılıyor mu, çalışmaya devam ediyor mu? Son başarılı değeri yerelde "
            "sakla ve hata durumunda onu kullan. Bunu servisi bilerek kapatıp test et."
        ),
        "terms": [
            {"en": "fail-static", "tr": "fail-static", "definition": "Üst sistem ulaşılamazken son bilinen iyi durumla çalışmayı sürdürme."},
            {"en": "blast radius", "tr": "blast radius", "definition": "Bir arızanın etkileyebileceği alanın büyüklüğü."},
            {"en": "convergence", "tr": "convergence", "definition": "Router’ların bir değişiklikten sonra yeni yollar üzerinde anlaşma süreci."},
            {"en": "drain", "tr": "drain", "definition": "Bakımdan önce trafiği bir bileşenden başka yere kaydırma."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
