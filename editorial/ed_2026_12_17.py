"""17 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-17"

INTRO = (
    "Konsensüs grubunun üyelerini canlı sistemde değiştirmek, yazması en tehlikeli işlerden "
    "biri. Databricks, Lakebase’te her commit’in arkasındaki Paxos quorum’unu yazma sürerken nasıl "
    "değiştirdiğini anlatıyor. Yanında Microsoft’tan, 36.000 GPU’luk eğitimde checkpoint’in "
    "neden bant genişliğiyle değil küçük mesajlarla tıkandığı."
)

DRAFTS = [
    {
        "url": "https://www.databricks.com/blog/how-we-swap-paxos-quorum-behind-every-lakebase-postgres-commit",
        "slot": "cover",
        "title_tr": "Çoğunluğu oy kullanırken değiştirmek: Lakebase’te safekeeper’ların canlı migration’ı",
        "difficulty": "ileri",
        "tags": ["distributed systems", "consensus", "Postgres", "reliability"],
        "summary": (
            "Lakebase Postgres’te yüksek erişilebilirlik depolamada başlıyor: her commit, istemciye "
            "dönmeden önce bir **safekeeper** çoğunluğuna yazılıyor. Safekeeper’lar Postgres’in "
            "write-ahead log’unu (WAL) tutan depolama düğümleri ve her veritabanının "
            "safekeeper’ları availability zone’lara yayılmış. Üç safekeeper’la bir tanesi düşse "
            "veritabanı commit etmeyi sürdürüyor ama artık başka bir arızayı kaldıramıyor; "
            "yedeklilik için eksik olanı veritabanı yazma yaparken değiştirmek gerekiyor. "
            "Bakım, donanım emekliliği ve yük dengeleme de değişim nedenleri.\n\n"
            "Zor kısım bayt kopyalamak değil: **her commit’te kimin oy hakkı olduğunu, "
            "işlemler commit olurken değiştirmek.** Yanlış yapılırsa iki yazıcı da kendisinde "
            "çoğunluk olduğuna inanıp aynı veritabanının iki geçerli ama çelişkili geçmişini "
            "üretebilir. Raft ve birçok Multi-Paxos sisteminde üyelik değişikliği konsensüs "
            "leader’ından geçip konsensüs log’una yazılır. Lakebase’te leader Postgres compute’u "
            "ve birçok compute sıfıra ölçeklenmiş; sadece bir makineyi değiştirmek için hepsini "
            "uyandırmak istemediler. Çözüm: değişiklik leader’ın elinden alınıp ayrı bir servise, "
            "**Storage Controller**’a verildi; üyelik değişikliklerini konsensüs log’u dışında "
            "kendisi sıralıyor ve **joint consensus** ile doğrudan safekeeper’lara uyguluyor. "
            "Sıfıra ölçeklenmiş veritabanı uyur durumda kalıyor, çalışan bir veritabanı "
            "yeniden başlamadan sürüyor.\n\n"
            "**Mekanizma.** Üyelik açık bir konfigürasyon olarak her değişimde artan bir sayacla, "
            "**generation** ile sürümleniyor. Generation bir **fencing token**: yeni olan her "
            "eskiyi geçersiz kılıyor ve iki farklı konfigürasyon aynı generation’ı paylaşmıyor; "
            "safekeeper’lar konfigürasyonu kalıcı yazıyor ve kendi generation’ından farklı "
            "oy ve WAL isteklerini reddediyor. Generation, Paxos **term**’inden önce kontrol "
            "ediliyor: term ‘şimdiki yazıcı kim?’, generation ‘şimdiki üyeler kim?’ sorusunu "
            "cevaplıyor ve yazıcıyı üyeler seçtiği için önce üyeler netleşmeli. Controller "
            "otoriter konfigürasyonu güçlü tutarlı bir veritabanında tutuyor ve atomik **compare-"
            "and-swap** ile değiştiriyor; iki eşzamanlı deneme aynı sonraki generation’ı "
            "oluşturamıyor, böylece birden çok controller instance’ı yarışsa bile tek bir "
            "kalıcı sıra var.\n\n"
            "Sürümleme hangi konfigürasyonun kazandığını söylüyor ama hepsinin aynı anda "
            "geçmesini sağlamıyor; bir süre bazıları eski konfigürasyonla çalışıyor. "
            "{A, B, C}’den doğrudan {B, C, D}’ye atlamak, çakışmayan çoğunluklarla iki "
            "tarafın da commit edebildiği naif yer değiştirmedir. Bu yüzden geçiş iki fazlı: önce "
            "yeni konfigürasyon duyuruluyor, sonra iki koşul sırayla sağlandığında "
            "tamamlanıyor; birlikte bir bariyer oluşturuyorlar. (Yazının geri kalan adımlarını "
            "okuyamadım; orijinale bak.)"
        ),
        "key_points": [
            "Üyelik değişikliği ayrı bir sorundur: kimin oy kullandığı, kimin yazdığından önce netleşmeli.",
            "Fencing token (generation) eski konfigürasyonu geçersiz kılar.",
            "Compare-and-swap, eşzamanlı denemelere tek bir sıra verir.",
            "Eski ve yeni çoğunluğun kesişmediği anlık bir pencere bırakan doğrudan geçiş güvensizdir; iki fazlı joint consensus gerekir.",
            "Değişikliği konsensüs leader’ının dışına almak, uyuyan veritabanlarını uyandırmadan işi yapar.",
        ],
        "why_it_matters": (
            "‘Bir düğümü değiştir’ rutin gibi görünür ama durumlu bir kümede güvenlik "
            "garantisini zorlaştırır. Bu yazı, konsensüs literatürünün üyelik değişikliği "
            "kısmının gerçek bir sistemde nasıl uygulandığını gösteriyor."
        ),
        "for_you": (
            "Konsensüs yazmasan da fencing token fikrini her yerde kullanabilirsin: bir kilit ya da "
            "lease aldığında artan bir sayı (token) da al ve her yazma isteğine ekle; depolama, "
            "daha eski token’lı bir isteği reddetsin. Böylece gecikmiş ya da kopmuş bir eski "
            "sahip, yeni sahibin verisini bozamaz."
        ),
        "terms": [
            {"en": "write-ahead log (WAL)", "tr": "write-ahead log (WAL)", "definition": "Değişikliklerin kalıcı hâle gelmeden önce sırayla yazıldığı kayıt; veritabanı bundan yeniden kurulabilir."},
            {"en": "quorum", "tr": "quorum", "definition": "Bir kararın geçerli sayılması için gereken çoğunluk."},
            {"en": "fencing token", "tr": "fencing token", "definition": "Eski bir sahibin işlem yapmasını engelleyen, sürekli artan numara."},
            {"en": "joint consensus", "tr": "joint consensus", "definition": "Üyelik değişirken hem eski hem yeni çoğunluğun onayını isteyen geçiş yöntemi."},
            {"en": "compare-and-swap (CAS)", "tr": "compare-and-swap (CAS)", "definition": "Bir değeri yalnızca beklenen önceki değeri hâlâ taşıyorsa güncelleyen atomik işlem."},
        ],
    },
    {
        "url": "https://devblogs.microsoft.com/engineering-at-microsoft/checkpointing-llm-training-at-36000-ranks-what-broke-and-what-scaled/",
        "slot": "brief",
        "title_tr": "Checkpoint’i yavaşlatan bant genişliği değil, küçük mesajlardı: 36.000 rank’lik koordinasyon",
        "difficulty": "ileri",
        "tags": ["ML infrastructure", "distributed training", "performance", "Redis"],
        "summary": (
            "Büyük model checkpoint’i genelde bant genişliği problemi sayılır ve o kısım iyi "
            "paralelleşir: her rank kendi shard’ını yazar. Microsoft’un sorunu çok daha küçüktü: "
            "tensor yazımlarının etrafında her rank’in neyin nereye kaydedildiği konusunda "
            "diğerleriyle anlaşması gerekiyor. Birkaç kilobaytlık bu mesajlar birkaç bin rank’te "
            "checkpoint başına onlarca saniye aldı; 36.000 simüle rank’te ve stres boyutlu yükte "
            "checkpoint hiç bitmedi. Koordinasyon 20 dakika sürüyorsa her 10 dakikada bir "
            "checkpoint alamazsın; checkpoint sıklığı bir arızada ne kadar işin yeniden "
            "hesaplanacağını belirliyor.\n\n"
            "Eski yapı PyTorch’un TCPStore’unun eski backend’i ve rank 0’ın sırayla tek tek "
            "okuduğu bir döngüydü. Üç sorun: sabit okuma sırası (rank 17 yavaşsa rank 0 "
            "diğerlerini bekliyor), 36.000 okumanın tamamını rank 0’ın yapması ve tek thread’li "
            "sunucu. Çözüm erişim kalıbını değiştirmek: ayrı bir **Redis** sunucusu, her rank’in "
            "kendi key’ine (TTL’li) aynı anda yazması, rank 0’ın sırayla değil **MGET** ile "
            "toplu okuyup gelenleri tutması ve gelmeyeni backoff ile yoklaması, scatter’ın "
            "parti parti boru hattıyla yapılması. 4.096 rank’te scatter yaklaşık 11 kat, "
            "gather 14 kat hızlandı (20,2 sn → 1,9 sn ve 17,5 sn → 1,2 sn); 64 kat daha çok "
            "rank’te eski yapı 190-200 kat yavaşlarken yeni yapı 34-43 kat yavaşladı.\n\n"
            "Sürpriz: tek okuyucu darboğazı. Sunucu yükü tepe noktada saniyede 10.000 işlemin "
            "altında kaldı; yavaş olan, rank 0’daki tek bir Python sürecinin rank başına bir "
            "gidiş-dönüş yapıp payload’ları tek tek deserialize etmesiydi. Daha çok Redis "
            "sunucusu bunu hızlandırmıyordu; **toplu işlem** en çok işe yaradı (36.000 rank’te "
            "scatter 22,2 dakikadan 8,4 dakikaya). Thread’ler yardım etmedi: deserialization "
            "Python’un GIL’i altında CPU işi. Bir hata dersi de: ilk sürümde rank’ler paylaşılan "
            "bir listeye push edip rank 0 pop ediyordu; Redis istemcisi zaman aşımında yeniden "
            "denediği için, pop başarılı olup cevap kaybolunca yeniden deneme boş buldu ve "
            "rank 0 sonsuza dek bekledi. Çözüm: rank başına anahtar ve yıkıcı olmayan GET/MGET, "
            "her şey gelince silme ve yedek olarak TTL. (Yazının sonunu okuyamadım.)"
        ),
        "key_points": [
            "Ölçekte darboğaz çoğu zaman büyük veri değil, çok sayıda küçük mesajın koordinasyonudur.",
            "Sabit sırayla okumak yavaş bir üyeyi herkese bekletir; gelen kadarını topla.",
            "Tek okuyucu darboğazında sunucu eklemek yardım etmez; okuma kalıbını toplu yap.",
            "Yıkıcı okuma (pop) ile otomatik yeniden deneme birlikte güvenli değildir.",
        ],
        "for_you": (
            "Çok sayıda iş parçasının sonucunu toplayan kodunda (toplu API çağrısı, paralel worker’lar) "
            "sonuçları tamamlanma sırasıyla topla (`as_completed`) ve bir kuyruğa yazarken yıkıcı "
            "okuma yerine anahtarlı, idempotent bir yapı kullan. Yeniden denenen işlemlerde ikinci "
            "çalıştırma birincinin sonucunu bozmamalı."
        ),
        "terms": [
            {"en": "checkpointing", "tr": "checkpointing", "definition": "Eğitimin durumunu düzenli aralıklarla kaydedip arızada oradan devam etme."},
            {"en": "rank", "tr": "rank", "definition": "Dağıtık eğitimde bir sürecin (çoğunlukla bir GPU’nun) sıra numarası."},
            {"en": "scatter/gather", "tr": "scatter/gather", "definition": "Bir süreçten tümüne veri dağıtma ve tümünden bir sürece veri toplama işlemleri."},
            {"en": "GIL", "tr": "GIL", "definition": "Python’da aynı anda yalnızca bir thread’in bayt kodu çalıştırmasına izin veren kilit."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
