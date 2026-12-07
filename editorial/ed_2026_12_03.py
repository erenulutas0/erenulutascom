"""3 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-03"

INTRO = (
    "Failover planı, kalan bölge yükü kaldıramazsa ikinci bir kesintiye dönüşür. Uber bunu "
    "2020’de yaşadı ve bugün servisleri canlı trafikle sürekli sınıyor. Yanında Cloudflare’in "
    "post-quantum takvimini öne çekmesi var."
)

DRAFTS = [
    {
        "url": "https://www.uber.com/blog/validating-production-failovers/",
        "slot": "cover",
        "title_tr": "Canlı trafikle load test: Uber failover kapasitesini Muttloader ile nasıl doğruluyor",
        "difficulty": "ileri",
        "tags": ["resilience", "load testing", "production", "SRE"],
        "summary": (
            "Ekim 2020’de Uber’in bir bölgesinde teslimat siparişlerini izleyen kritik veritabanı "
            "kümesi çöktü. Ekipler bölgesel failover yaptı, ama zaten yoğun olan diğer bölge "
            "yükü kaldıramadı: mitigation kendi başına bir kesinti oldu. Şirket çapındaki "
            "production tatbikatları gerçekçiydi ama koordinasyonu ağırdı ve tek bir yetersiz "
            "servis hepsini iptal edebiliyordu. Staging ve sentetik yük de yetmedi: ortamı "
            "güncel tutmak imkânsıza yakın, gerçek trafiği taklit etmek zor, yazma isteklerini "
            "tekrar oynatmak riskli.\n\n"
            "**Muttloader**, service mesh load balancer’ındaki traffic drain’leri otomatikleştiriyor: "
            "canlı istekleri bir servisin daha az sayıda instance’ına kaydırarak yükü artırıyor. "
            "Girdi iki şey: servis ve hedef yük (genelde CPU yüzdesi). Trafiği bir **PID "
            "controller** yönetiyor: hedefe olan farkı hesaplayıp kaydırma oranını ayarlıyor ve "
            "trafik dalgalansa da hedefi korumaya çalışıyor.\n\n"
            "Yazının cümlesiyle güvenlik ürünün kendisi. Test öncesi **eligibility** kontrolü: "
            "kapasite zone’lara dengeli mi, trafik yeterince yüksek ve istikrarlı mı, hızlı geri "
            "yönlendirme mümkün mü, CPU istek sayısıyla öngörülebilir artıyor mu. Test sırasında "
            "yüzlerce sinyal izleniyor; servis alarmlarına daha sıkı eşiklerle abone olunuyor. "
            "En iyi overload göstergelerinden biri **request queue processing latency**: cevap "
            "gecikmesinden önce yükseliyor. Beklenmeyen bir process exit, ağda paket kaybı ya da "
            "şirket çapında kilit testi hemen durduruyor. Platformun kendi hatalarına karşı da "
            "her kod değişikliği sentetik, düşük öncelikli servislerde uçtan uca testten geçiyor."
        ),
        "key_points": [
            "Failover hedefi, kalan kapasite ölçülmedikçe bir varsayımdır.",
            "Production trafiğini kaydırmak, yan etki riski olmadan gerçek yük yaratır.",
            "Kuyruk bekleme süresi, gecikme patlamadan önce uyaran erken sinyaldir.",
            "Güvenli test edilemeyen servisi hiç test etmemek bilinçli bir tercihtir.",
            "Testi yapan platformun kendisi de arıza kaynağı olabilir.",
        ],
        "why_it_matters": (
            "Deploy’lar sürekli aktığı için son tatbikatın üzerinden geçen süre arttıkça güven "
            "azalır. Küçük, otomatik ve sık testler bu açığı kapatır."
        ),
        "for_you": (
            "Servisin tek instance’ının kaldırabileceği RPS’i bil: iki instance’tan birini "
            "kapatıp yük testi yap ve CPU, kuyruk bekleme süresi ve p99’u izle. Testten önce "
            "durdurma eşiklerini yaz. Thread pool ya da connection pool bekleme süresini "
            "metrik olarak dışa aç; overload’ı ilk o gösterir."
        ),
        "terms": [
            {"en": "failover", "tr": "failover", "definition": "Arıza durumunda trafiği sağlıklı bölge ya da kopyaya geçirme."},
            {"en": "traffic drain", "tr": "traffic drain", "definition": "İstekleri belirli instance’lardan uzaklaştırıp diğerlerine yönlendirme."},
            {"en": "PID controller", "tr": "PID controller", "definition": "Hedef ile ölçüm arasındaki farka göre çıktıyı sürekli ayarlayan kontrol döngüsü."},
            {"en": "overload", "tr": "overload", "definition": "Gelen işin sistemin işleyebileceğinden fazla olması."},
        ],
    },
    {
        "url": "https://blog.cloudflare.com/project-quantum-leap/",
        "slot": "brief",
        "title_tr": "Cloudflare post-quantum hedefini 2029’dan 2027’ye çekti",
        "difficulty": "orta",
        "tags": ["cryptography", "post-quantum", "TLS", "security"],
        "summary": (
            "Cloudflare, tamamen post-quantum olma hedefini 2029’dan **2027**’ye aldı; gerekçe "
            "AI destekli araştırmaların riski hızlandırması ve ABD güvenlik kurumlarının ortak "
            "açıklaması. Açıklama, yakın ve yaygın bir tehdit olmadığını da söylüyor. Bugün "
            "tarayıcılardan Cloudflare’e gelen bağlantıların yüzde 73’ü post-quantum şifreli. "
            "Önce encryption yapıldı, çünkü bugün kaydedilen trafik ileride çözülebilir; "
            "authentication ise ileride kırılsa geçmiş konuşmaları açığa çıkarmaz. Şimdi o da "
            "hızlanıyor: 2027 ikinci çeyreğinde post-quantum JWT, TLS ve SSH desteği hedefleniyor."
        ),
        "key_points": [
            "‘Harvest now, decrypt later’ yüzünden uzun süre gizli kalacak veri bugün korunmalı.",
            "Geçiş yıllar sürer; çok taraflı protokollerde herkesin güncellenmesi gerekir.",
        ],
        "for_you": (
            "Kriptografi algoritmalarını koda sabitleme: kütüphane ve TLS sürümünü güncel tut, "
            "JWT imza algoritmasını konfigürasyondan oku. Bir gün değiştirmek gerekecek."
        ),
        "terms": [
            {"en": "post-quantum cryptography", "tr": "post-quantum cryptography", "definition": "Kuantum bilgisayarlara karşı dayanıklı olacak şekilde tasarlanan algoritmalar."},
            {"en": "harvest now, decrypt later", "tr": "harvest now, decrypt later", "definition": "Şifreli veriyi bugün toplayıp ileride çözmeyi bekleme saldırısı."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
