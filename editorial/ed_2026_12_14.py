"""14 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-14"

INTRO = (
    "750 PB veri ve 1,5 milyon çekirdek, üç yıl, sıfır kesinti. Uber’in data lake göçü, "
    "‘veriyi taşı’ işinin aslında tutarlılık, bant genişliği ve eski varsayımlarla ilgili "
    "olduğunu gösteriyor."
)

DRAFTS = [
    {
        "url": "https://www.uber.com/blog/uber-data-lake/",
        "slot": "cover",
        "title_tr": "Hibrit data lake: Uber 750 PB’ı kesintisiz GCP’ye nasıl taşıdı",
        "difficulty": "ileri",
        "tags": ["data engineering", "migration", "data lake", "cloud"],
        "summary": (
            "Uber üç yıl içinde tüm batch data lake’ini (750 PB veri, 1,5 milyon çekirdek) on-prem "
            "Hadoop altyapısından GCP’ye taşıdı. Kasım 2026’da son on-prem zone’lar kapatılınca "
            "göç yüzde 100’e ulaştı. Göç yedi on-prem zone üzerinden sırayla, sabit bir bulut "
            "bütçesi ve kısıtlı bir ağ bağlantısıyla, üretim iş yükleri çalışmaya devam ederken "
            "yürüdü. Hedef, bu taşınmanın kullanıcılar için görünmez olmasıydı.\n\n"
            "**Kısıtlar.** Her zone’un kapatma tarihine kadar tüm iş yüklerinin ve verilerin "
            "taşınması gerekiyordu; şirket yalnızca onaylı bütçe kadar paralel çalışabiliyor, "
            "dolayısıyla aşırı kapasite yoktu; on-prem ile bulut arası bant genişliği sınırlıydı; "
            "ve kesinti olmamalı, yalnızca sınırlı veri gecikmesi kabul edilebilirdi.\n\n"
            "**İki göl, tek isim alanı.** Göçün birimi bir compute resource pool (YARN kuyruğu ya "
            "da Kubernetes cluster’ı) idi; ama veri lineage’i izler, yani bir pool’u taşımak "
            "üreticileri ve tüketicileri iki ortama bölüyordu. Sonuç iki arada var olan data "
            "lake’ti, her biri isim alanının bir kısmında yetkili. Bir bağımlılık ya uzaktan "
            "okunup her okumada ortamlar arası bant genişliği tüketebilir ya da yerel bir "
            "kopyadan okunup her değişiklikte bant genişliği tüketebilirdi. Karar, sınırı geçen "
            "bayt ile değişen bayt arasındaki dengeye bağlı: yüzlerce pipeline’ın okuduğu ve "
            "nadiren değişen bir veri kopyayı hak ediyor; her saat yeniden yazılan ama günde "
            "birkaç kez okunan büyük bir veri uzaktan okunmalı. Cloudlake bu seçimi **veri seti "
            "başına** yapıyor ve sonucu iş yükünden tek bir mantıksal isim alanıyla gizliyor: "
            "Spark ve Presto tabloyu adıyla sorguluyor, verisi on-prem’de, GCP’de ya da ikisinde "
            "olsa da sorgu değişmiyor.\n\n"
            "**Mekanizmalar.** Biri on-prem biri bulutta iki federe Hive Metastore, tablo "
            "metadata’sını birleşik isim alanında yönetiyor. Bir veri seti diğer ortamdaysa "
            "konumu şeffaf biçimde çözülüyor. Veri seti başına **tek yazma birincili** (single "
            "write primary) tutarlılığı koruyor. Sorgu yönlendirmesi **freshness** sınırıyla "
            "yapılıyor: uygun hiçbir ortam yoksa sorgu mevcut bir kopyada yine çalışıyor ve "
            "kullanıcı bir veri tazeliği uyarısı görüyor; uygun ortamlar arasında yerleşim yine "
            "hesaplama müsaitliğini izliyor, çünkü her sorguyu birincili tutan tarafa yollamak o "
            "tarafı aşırı yüklerdi. Zamanlanmış ETL pipeline’ları başlamadan önce upstream "
            "veri setlerinin sağlığına bakıyor; yetişmemişse koşu bekletilip yeniden kontrol "
            "ediliyor ve sınırlı bir gecikmeden sonra serbest bırakılıyor, böylece hiçbir "
            "pipeline süresiz engellenmiyor. On-prem zone’lar kapandıkça yalnızca bulutta "
            "bulunan veri artıyor ve uzak okumalar istisna değil yapısal hâle geldi; bu yüzden "
            "ağ hattı sürekli yönetilen bir kaynak oldu ve I/O ağırlıklı pipeline’lar "
            "otomatik olarak buluta taşındı.\n\n"
            "**Depolama şeffaflığı.** HDFS ve GCS’nin nesne modeli, yazma semantiği ve yol "
            "kuralları farklı; yıllar içinde biriken binlerce pipeline HDFS varsayımlarına ve "
            "sabit kodlanmış yollara göre yazılmıştı. Her pipeline’ı tek tek güncellemek "
            "yerine platform seviyesinde anlamsal boşluğu kapatan depolama soyutlamaları "
            "yazıldı (örneğin Spark için optimize edilmiş committer’lar). Yazı bu uzun serinin "
            "ilk bölümü."
        ),
        "key_points": [
            "Göçün birimini veri ve bağımlılık grafiğine (lineage) göre planla; yalnızca ekip sınırına göre değil.",
            "Her veri seti için ‘kopyala mı, uzaktan mı oku’ kararı, okunan bayt ile değişen bayt dengesidir.",
            "Tek mantıksal isim alanı, göçü kullanıcıdan gizleyen en önemli soyutlamadır.",
            "Eski bir pipeline’ı bekleterek tazelik sağlamak, sınırlı gecikme karşılığında doğruluk verir.",
            "Depolama semantiği farkını her uygulamada değil, platform katmanında kapat.",
        ],
        "why_it_matters": (
            "Büyük göçlerin zorluğu veri kopyalamak değil, kopya durumunda olan iki dünyanın "
            "tutarlı kalması ve eski varsayımların kırılmaması. Bu yazı bunun somut mekanizmalarını "
            "veriyor."
        ),
        "for_you": (
            "Bir veritabanı ya da depolama göçü planlıyorsan üç şey yap. **(1)** Uygulamanın "
            "veriye erişimini tek bir arayüzün (repository, storage client) arkasına al ki hedef "
            "değişince çağıranlar değişmesin. **(2)** Göç sırasında her tablo için tek bir yazma "
            "birincili belirle. **(3)** Eski ve yeni sistemi aynı sorgularla çalıştırıp sonuç "
            "satır sayılarını ve özet değerlerini karşılaştıran bir doğrulama betiği yaz."
        ),
        "terms": [
            {"en": "data lineage", "tr": "data lineage", "definition": "Bir veri setinin hangi kaynaklardan üretildiğini ve nerede kullanıldığını gösteren bağımlılık grafiği."},
            {"en": "Hive Metastore (HMS)", "tr": "Hive Metastore (HMS)", "definition": "Tablo şemalarını ve konumlarını tutan metadata servisi."},
            {"en": "single write primary", "tr": "single write primary", "definition": "Bir veri setine yazmaya yetkili tek bir kopya; diğerleri okuma amaçlıdır."},
            {"en": "hybrid", "tr": "hybrid", "definition": "On-prem ve bulutun birlikte çalıştığı dağıtım modeli."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
