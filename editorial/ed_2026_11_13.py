"""13 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-13"

INTRO = (
    "Saldırgan tarafta da agent orchestration dönemi başladı. Cloudflare, otonom penetration "
    "testing framework’lerinin birkaç haftada nasıl çoğaldığını ve savunma tarafının nereden "
    "başlaması gerektiğini anlatıyor."
)

DRAFTS = [
    {
        "url": "https://blog.cloudflare.com/adapting-to-ai-penetration-testing-orchestrators/",
        "slot": "cover",
        "title_tr": "Saldırı artık paralel agent’larla geliyor: AI pentest orchestrator’larına karşı savunma",
        "difficulty": "orta",
        "tags": ["security", "agent", "WAF", "credentials"],
        "summary": (
            "LLM tabanlı penetration testing ve orchestration framework’lerinin sayısı son bir "
            "ayda patladı. Birkaç hafta önce otonom saldırı akışlarını otomatikleştiren açık kaynak "
            "**ARTEX** neredeyse tek örnekti; yazıya göre son üç günde 50’den fazla framework "
            "ailesi Cloudflare müşterilerini taramayı denedi. ARTEX’in yazarı 8 Ekim’de depoyu "
            "kaldırdı, ama ardından 12 binden fazla depo ve yüzlerce fork ortaya çıktı. AI pentest "
            "ve exploit araçlarından gelen günlük istek 1 Ekim’den beri 30 kat arttı.\n\n"
            "Bu araçlar ortamı bir graf olarak haritalayıp birçok paralel agent’la keşif, "
            "doğrulama ve saldırı yürütüyor. Cloudflare’e göre değişen şey şu: insan becerisi "
            "artık sınır değil, hız ve ölçek artıyor ve dışarıya açık servislerdeki küçük "
            "yapılandırma hataları sistematik biçimde bulunuyor.\n\n"
            "**Olay incelemelerinden ders.** Cloudflare’in ekibi birkaç vakada saldırganın bir "
            "hyperscaler ortamına girip oradan müşterinin Cloudflare ortamına geçtiğini gördü. "
            "Kök neden tekrar ediyor: CI/CD pipeline’larında duran, **süresiz ve statik token’lar** "
            "ortamlar arası geniş yetki veriyordu. Bir vakada IP kısıtı ve rate limit’i olmayan "
            "bir API token ele geçirilmiş; `artex-*` adlı çok sayıda Worker oluşturulmuş ve bir "
            "saatte 400 veritabanı dump isteği görülmüş.\n\n"
            "**Önerilen Modern Security Model altı ayaklı:** gelişmiş kurallı ve rate limit’li "
            "WAF; müşteriye açık uygulamalarda anomaly detection; bot defense; yüksek riskli "
            "uygulamalar için kimlik kapılı erişim; doğrulanmış şemalar ve açık güvenlik "
            "kontrolleri; saldırıları görmek için threat intelligence."
        ),
        "key_points": [
            "Otonom araçlar küçük hataları yorulmadan arar; ‘kimse bunu fark etmez’ varsayımı geçersiz.",
            "En sık kırılan yer sızmış, süresiz ve geniş yetkili token’lar.",
            "Bir ortamdaki ele geçirme, paylaşılan kimlik bilgileriyle diğer ortama sıçrar.",
            "Bir projenin kaldırılması tehdidi bitirmez; fork’lar çoğalabilir.",
            "Tek kontrol yetmez; WAF, kimlik, şema doğrulama ve izleme birlikte gerekir.",
        ],
        "why_it_matters": (
            "Saldırı maliyeti düşünce küçük projeler de hedef olur. Savunmanın en ucuz kısmı "
            "bugün yapılabilecek kimlik bilgisi temizliğidir."
        ),
        "for_you": (
            "Bu hafta üç şey yap. **(1)** CI/CD secret’larını listele; süresiz olanları kısa "
            "ömürlü token’a ya da OIDC federation’a çevir. **(2)** Her token’a yalnızca gereken "
            "scope’u ver, mümkünse IP kısıtı ekle. **(3)** Giriş ve arama gibi endpoint’lere rate "
            "limit koy ve depoda secret taraması (`gitleaks` gibi) çalıştır."
        ),
        "terms": [
            {"en": "penetration testing", "tr": "penetration testing", "definition": "Zayıflıkları bulmak için bir sisteme izinli saldırı denemesi."},
            {"en": "lateral movement", "tr": "lateral movement", "definition": "İlk girişten sonra aynı ağ ya da hesap içinde diğer sistemlere yayılma."},
            {"en": "WAF", "tr": "WAF", "definition": "Web application firewall: HTTP isteklerini kurallara göre süzen koruma katmanı."},
            {"en": "least privilege", "tr": "least privilege", "definition": "Bir kimliğe yalnızca işini yapmak için gereken en az yetkiyi verme."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
