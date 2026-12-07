"""18 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-18"

INTRO = (
    "Batch job gece çalışıyorsa analist dünün verisine bakar. United Airlines, işlemsel "
    "veritabanındaki değişiklikleri change data capture ile dakikalar içinde Apache Iceberg "
    "tablolarına akıtan bir pipeline kurmuş."
)

DRAFTS = [
    {
        "url": "https://aws.amazon.com/blogs/architecture/how-united-airlines-streams-database-changes-to-apache-iceberg-with-amazon-data-firehose/",
        "slot": "cover",
        "title_tr": "Batch yerine değişikliği akıt: United Airlines’ın CDC ile Iceberg pipeline’ı",
        "difficulty": "orta",
        "tags": ["data engineering", "CDC", "Apache Iceberg", "streaming"],
        "summary": (
            "United Airlines, çok yıllı bir modernizasyon sırasında operasyonel Aurora MySQL "
            "veritabanındaki sık değişen referans verisini yeni analitik sisteme neredeyse gerçek "
            "zamanlı taşımak zorundaydı. Eski batch süreci yetişemiyor, ekipler bayat veriyle "
            "karar veriyordu.\n\n"
            "Pipeline şöyle: bir **CDC** motoru (United’da AWS DMS) veritabanı değişikliklerini "
            "Kinesis Data Streams’e yazıyor; bir Lambda her kaydın hangi tabloya ve hangi işlemle "
            "gideceğini belirliyor; Amazon Data Firehose kayıtları S3 üzerindeki **Iceberg** "
            "tablosuna Parquet dosyaları olarak yazıyor, insert, update ve delete’leri uygulayıp "
            "yeni bir snapshot commit ediyor. Teslimat adımı için ayrı bir uygulama ya da sunucu "
            "yönetilmiyor. United’ın testlerinde ortalama sorgu gecikmesi 5 kat iyileşmiş, "
            "downstream ETL job süresi yarıya inmiş.\n\n"
            "Operasyonel ayrıntılar öğretici. MySQL tarafında `binlog_format=ROW`, "
            "`binlog_row_image=FULL` gerekiyor ve binlog saklama süresi replikasyonun durabileceği "
            "en uzun süreden uzun olmalı; yoksa baştan full load gerekir. Üretimde CDC "
            "kullanıcısı yalnızca gereken ayrıcalıklara sahip olmalı ve bağlantı SSL ile "
            "doğrulanmalı. Bir de takas var: örnek şablondaki 3 saniyelik kısa Firehose buffer’ı "
            "sonuçları hızlı gösteriyor ama birkaç saniyede bir snapshot ve delete dosyası "
            "üretiyor; production öncesi buffer, hata yönetimi ve izleme yeniden ayarlanmalı. "
            "Yazıdaki şablon, United’ın pre-production uygulamasının bilerek sadeleştirilmiş hâli."
        ),
        "key_points": [
            "CDC, tabloyu tekrar tekrar kopyalamak yerine yalnızca değişikliği taşır.",
            "Log saklama süresi, tüketicinin durabileceği en uzun süreden büyük olmalı.",
            "Küçük buffer tazelik kazandırır ama çok sayıda küçük dosya üretir; bu bir takas.",
            "Açık tablo formatı (Iceberg) aynı veriyi farklı sorgu motorlarıyla okutur.",
        ],
        "why_it_matters": (
            "İşlemsel veriyi analitiğe taşımak neredeyse her şirketin sorunu. CDC deseni, "
            "kaynağı yormadan tazelik sağlamanın standart yolu."
        ),
        "for_you": (
            "Yerelde denemek için Postgres’te logical replication ve **Debezium** ile bir "
            "tablonun değişiklik akışını izle. Tüketiciyi idempotent yaz: aynı değişiklik iki "
            "kez gelebilir, birincil anahtara göre upsert yap. Replication slot’un geride "
            "kalmasını mutlaka izle; tüketici durursa veritabanı diskte WAL biriktirir."
        ),
        "terms": [
            {"en": "change data capture (CDC)", "tr": "change data capture (CDC)", "definition": "Veritabanındaki insert, update ve delete’leri log’dan okuyup başka sistemlere akıtma."},
            {"en": "binlog", "tr": "binlog", "definition": "MySQL’in veri değişikliklerini sırayla kaydettiği binary log."},
            {"en": "Apache Iceberg", "tr": "Apache Iceberg", "definition": "Nesne depolamadaki veri için snapshot’lı, açık tablo formatı."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
