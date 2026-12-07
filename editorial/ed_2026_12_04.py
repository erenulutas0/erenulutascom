"""4 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-04"

INTRO = (
    "Sabit rate limit istek sayar; ama bir ağır sorgu binlerce ucuz istek kadar yük "
    "bindirebilir. Databricks, sürecin o anki sağlığına bakan ve tenant’lar arasında adil "
    "davranan bir admission control anlatıyor."
)

DRAFTS = [
    {
        "url": "https://www.databricks.com/blog/fair-and-adaptive-admission-control-multi-tenant-systems",
        "slot": "cover",
        "title_tr": "Rate limit yetmeyince: Databricks’in adaptive admission control’ü",
        "difficulty": "ileri",
        "tags": ["reliability", "multi-tenancy", "load shedding", "JVM"],
        "summary": (
            "Databricks’te yüzlerce microservice binlerce tenant’a hizmet veriyor; bir müşterinin "
            "ani trafiği ortak servislerden diğerlerine yayılabiliyor. Dağıtık rate limiting ilk "
            "savunma hattı ama iki açığı var: **istek sayar, maliyeti değil** (bir pahalı sorgu "
            "çok sayıda ucuz metadata araması kadar CPU tüketebilir) ve **kapasiteyi sabit "
            "varsayar** (GC duraklaması, CPU throttling ya da yavaş bir bağımlılık o anki "
            "kapasiteyi küçültür). Sonuç kuyruk, retry ve yayılan yavaşlık.\n\n"
            "**Adaptive Admission Control (AAC)** ortak RPC framework’üne gömülü ve servis "
            "başına ayar istemiyor. Her istek için karar: hemen al, kuyruğa koy ya da reddet. "
            "Sürecin sağlığını scheduling gecikmesi örneklerinden okuyor: örneklerin büyük "
            "payı eşiği aşarsa eşzamanlılık limiti düşüyor; nadiren aşıyorsa ve aktif istekler "
            "limite yaklaşmışsa artıyor; diğer durumda sabit kalıyor.\n\n"
            "Aşırı yükte kapasite adil dağıtılıyor: kimlik, RPC metodu ile tenant kimliğinin "
            "birleşimi; bir tenant’a ne kadar çok kapasite harcandıysa kuyruktaki sırası o "
            "kadar geriye düşüyor, trafik önceliği de hesaba katılıyor. Thread tarafında her "
            "kabul edilen istek paylaşımlı havuz üzerinde kendi seri executor’ını alıyor; "
            "böylece thread kullanımı eşzamanlılık limitini izliyor. Bu bir sözleşme: handler "
            "kendi thread pool’unu açarsa onu kendisi boyutlandırmalı.\n\n"
            "**Sonuç.** Bir overload olayında sorunu yaratmayan tenant’ların erişilebilirliği "
            "yüzde 99,79’da kalmış (AAC öncesi benzer olayda yüzde 91,43); p90 gecikmeleri "
            "327 ms yerine 52 ms olmuş."
        ),
        "key_points": [
            "İstek sayısı yük değildir; maliyeti farklı istekler aynı kotayı hak etmez.",
            "Eşzamanlılık limiti çalışma anındaki sağlığa göre daralıp genişlemeli.",
            "Aşırı yükte ‘ilk gelen alır’ yerine tenant bazında adalet, gürültücü komşuyu sınırlar.",
            "Korumayı ortak framework’e koymak her ekibin ayrı yazmasını gereksiz kılar.",
        ],
        "why_it_matters": (
            "Overload çoğunlukla yavaşça başlar ve retry’larla büyür. Neyi reddedeceğine bilinçli "
            "karar veren bir servis, hepsini yavaşlatan bir servisten iyidir."
        ),
        "for_you": (
            "Basit bir sürümünü deneyebilirsin: endpoint başına bir semaphore ile eşzamanlı "
            "istek sınırı koy, dolunca hemen `429` ya da `503` ve `Retry-After` dön. Pahalı "
            "endpoint’lere ayrı ve küçük bir sınır ver. İstemcide retry’ı exponential backoff ve "
            "jitter ile yap."
        ),
        "terms": [
            {"en": "admission control", "tr": "admission control", "definition": "Gelen isteği kabul etme, bekletme ya da reddetme kararını veren mekanizma."},
            {"en": "concurrency limit", "tr": "concurrency limit", "definition": "Aynı anda işlenebilecek istek sayısının üst sınırı."},
            {"en": "load shedding", "tr": "load shedding", "definition": "Sistemi ayakta tutmak için bazı istekleri bilerek reddetme."},
            {"en": "CoDel", "tr": "CoDel", "definition": "Kuyrukta bekleme süresine bakarak birikmeyi boşaltan algoritma."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
