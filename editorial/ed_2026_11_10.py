"""10 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-10"

INTRO = (
    "Uber, sorgu motorunu JVM’den C++’a taşırken hızdan çok operasyonel olgunluğun zor "
    "kısım olduğunu anlatıyor. Meta ise GPU’lar yeni yetenekler eklerken derleyicinin geride "
    "kalması sorununu yeni bir soyutlamayla çözüyor."
)

DRAFTS = [
    {
        "url": "https://www.uber.com/blog/velox-at-uber/",
        "slot": "cover",
        "title_tr": "Hız kazancından önce operasyon işi: Uber, Presto’yu Velox üzerinde nasıl yeniden kurdu",
        "difficulty": "ileri",
        "tags": ["Presto", "query engine", "performance", "migration"],
        "summary": (
            "Uber’in Presto filosu her gün şirketin mühendislerinden, veri bilimcilerinden ve "
            "analistlerinden gelen yüz binlerce sorguyu cevaplıyor: onlarca cluster, binlerce host ve "
            "günde yüzlerce petabayt veri. Son iki yılda Presto ekibi bu filonun merkezindeki "
            "engine’i yeniden kurdu: Java’nın JVM tabanlı yürütmesi yerine, Meta’nın geliştirip açık "
            "kaynak yaptığı vektörize C++ yürütme motoru **Velox**’a taşıdı. Topluluğun "
            "**Prestissimo** dediği sonuç, aynı SQL’in aynı cluster’larda çok daha hızlı ve ucuz "
            "çalışması. Bugün Velox, Uber’deki uygun Presto trafiğinin yaklaşık yüzde 90’ını "
            "çalıştırıyor ve günde yaklaşık 100 petabayt veri işliyor; sorgu başarı oranı arttı, "
            "ortalama yürütme süresi yarıdan fazla düştü ve sorgu başına CPU tüketimi eski "
            "Java engine’e göre yaklaşık üçte iki azaldı.\n\n"
            "**Neden Velox?** Cluster’lar profillendiğinde CPU döngülerinin yüzde 90’ından "
            "fazlası yürütmenin tek bir aşamasında, diskten veri okuyup filtre uygulayan ve "
            "kolonları projekte eden operatörde harcanıyordu. JVM’in kutulanmış nesneleri, "
            "garbage collection’ı ve güvenilir biçimde SIMD’e vektörize edilemeyen bytecode’u "
            "ne kadar ayarlanırsa ayarlansın bu kadar veriyi verimli işlemeye uygun değildi. "
            "Aralık 2023’te yapılan ilk proof of concept’te, CPU bütçesine hükmeden scan ağırlıklı "
            "sorgularda 7 kata kadar CPU zamanı tasarrufu görüldü ve bu, yan proje olmaktan "
            "çıkarıp derin bir yatırıma dönüştürmeye yetti.\n\n"
            "**Asıl zorluk performans değildi.** Uber’in veri altyapısı çoğunlukla Go, Python ve "
            "Java üzerinde çalışıyor; C++’ın izi küçüktü. C++ için iç araçlar olgun değildi: "
            "build sistemleri, hata ayıklama akışları, CI entegrasyonu ve bağımlılık yönetimi "
            "hâlâ kurulacak şeylerdi. Yazının cümlesi: bunların hiçbiri Velox’un yürütme "
            "mantığıyla ilgili değildi, yeni türden bir süreci Uber ölçeğinde işletmenin "
            "operasyonel gerçeğiyle ilgiliydi ve projenin asıl ilk fazı buydu. Temel atılırken: "
            "**observability** için Prestissimo sürecine IBM ile geliştirilen bir önerinin "
            "üzerinden Prometheus entegre edildi (ana sürecin yanında küçük bir alt süreç "
            "prometheus-cpp ile metrikleri tamponluyor); **bellek yönetimi** başlı başına bir "
            "projeydi, çünkü native bir süreçte JVM’in garbage collector’ının normalde "
            "gizlediği hatalar affedilmiyor (Velox’un shared modda memory arbitrator’ı ve mmap "
            "allocator benimsendi). Trafik iki yönlendirme fazında geçirildi: ilk faz yüzde 0’dan "
            "yaklaşık yüzde 30’a, **her sorgunun önce shadow test edilmesiyle** (hem Java hem "
            "Velox’ta çalıştırıp sonuçları yan yana karşılaştırarak).\n\n"
            "**Parquet uyumu.** Uber’in data lake’inin çoğu Apache Parquet’te olduğundan "
            "uyumluluk zorunluydu ve ince hataların erken kaynağı oldu. Okuma tarafında Velox’un "
            "struct, array ve map gibi karmaşık tipler içindeki null değerlerle ilgili bazı "
            "durumlarda yanlış sorgu sonucu ürettiği bulunup düzeltildi; ekip bu hata kategorisini "
            "en ciddi sınıf olarak görüyor. Yazma tarafında Velox’un Parquet yazıcısı her yerde "
            "doğrudan yerine geçemedi: uçtan uca schema evolution’ı desteklemiyordu ve bazı "
            "zamanla ilgili tipler farklı kodlanıyordu; düzeltmeler upstream’e gönderiliyor.\n\n"
            "**Ölçülen kazanç.** İlk karşılaştırmalarda 1.000’den fazla benzersiz sorgu şeklini "
            "kapsayan 40.000’den fazla sorgu aynı kapasitede çalıştırıldı: Velox CPU zamanında "
            "3,73 kat, geçen sürede 2,5 kat iyileşme verdi. Aynı iş yükü **yüzde 30 daha az "
            "kapasiteyle** çalıştırıldığında bile Java’nın tam kapasitesini 3,55 kat CPU ve 1,47 "
            "kat süre iyileşmesiyle geçti. Daha sonra 48 çekirdekli yeni bir makine "
            "konfigürasyonunu sertifikalamak için Performance Improvement Factor çalışması "
            "yapıldı: canlı production trafiği, trafik yansıtma aracı Modulator ile iki "
            "aynı boyutlu test cluster’ına (biri Java, biri Velox) gönderildi ve sorgular özgün "
            "gönderim zamanlamalarıyla yeniden oynatıldı. O dönem Velox yalnızca trafiğin "
            "yüzde 50-60’ına uygun olduğundan, iki cluster’ın adil bir iş yüküyle yargılanması "
            "için kaynak olarak yalnızca Velox’a uygun trafik seçildi. Geçen yıl içinde Velox "
            "destekli Presto cluster sayısı yaklaşık yirmi kat artıp bir cluster’dan "
            "ikiden fazla düzineye çıktı. Coğrafi fonksiyonlar Presto CPU’sunun yaklaşık "
            "yüzde 15’ini oluşturduğundan, geometri desteği upstream’e katkı olarak "
            "gönderildi ve `ST_Contains` gibi fonksiyonlar uygulandı."
        ),
        "key_points": [
            "Yeni bir runtime’a geçişte zor kısım hız değil, build, debug, metrik ve bellek yönetimi gibi operasyonel olgunluktur.",
            "Her sorguyu önce eski ve yeni motorda çalıştırıp sonuçları karşılaştırmak (shadow testing), doğruluğu kanıtlar.",
            "Karşılaştırmayı adil yapmak için iki tarafa aynı ve her ikisinin de desteklediği trafiği ver.",
            "Yanlış sonuç hataları (karmaşık tiplerde null yönetimi gibi) hız kazancından önce gelen en ciddi hata sınıfıdır.",
            "Önce profille: CPU’nun yüzde 90’ı tek bir aşamadaysa optimizasyon orada başlar.",
        ],
        "why_it_matters": (
            "Büyük geçişler çoğunlukla ‘yeni teknoloji daha hızlı’ diye başlar ve ‘onu "
            "işletebilir miyiz’ diye uzar. Bu yazı, kazancın sayısını verirken kazancı mümkün "
            "kılan sıkıcı işi (araçlar, bellek, shadow test, uyumluluk) açıkça anlatıyor."
        ),
        "for_you": (
            "Bir sorgu ya da hesaplama motorunu değiştirmeyi düşünüyorsan (örneğin Pandas "
            "yerine Polars ya da DuckDB) aynı disiplini uygula. **(1)** Önce profille: zamanın "
            "çoğu hangi aşamada? **(2)** Eski ve yeni yolu aynı gerçek girdiyle çalıştırıp "
            "çıktıları karşılaştıran bir betik yaz (shadow test), sonucu sayılarla göster. "
            "**(3)** Null, boş ve uç değerlerle özel test yaz; yanlış sonuç hatalarının çoğu "
            "orada çıkar. **(4)** Geçişi yüzde 5, 30, 100 gibi aşamalarla yap ve her aşamada "
            "geri dönüş yolunu koru."
        ),
        "terms": [
            {"en": "vectorized execution", "tr": "vectorized execution", "definition": "Veriyi satır satır değil toplu bloklar hâlinde, SIMD gibi donanım yetenekleriyle işleme."},
            {"en": "shadow testing", "tr": "shadow testing", "definition": "Yeni sistemi gerçek trafikle, sonuçlarını kullanıcıya göstermeden eskisiyle yan yana çalıştırıp karşılaştırma."},
            {"en": "schema evolution", "tr": "schema evolution", "definition": "Bir tablonun şemasının zamanla verileri bozmadan değiştirilebilmesi."},
            {"en": "memory arbitrator", "tr": "memory arbitrator", "definition": "Sorgular arasında bellek paylaşımını ve sınırları yöneten bileşen."},
        ],
    },
    {
        "url": "https://engineering.fb.com/2026/11/10/open-source/tlx-a-hardware-native-gpu-compiler-for-production-ml/",
        "slot": "brief",
        "title_tr": "Thread değil, warp group: Meta’nın TLX ile GPU yeteneklerine derleyiciyi beklemeden erişmesi",
        "difficulty": "ileri",
        "tags": ["GPU", "compiler", "performance", "ML infrastructure"],
        "summary": (
            "Meta’da ML iş yükleri PyTorch merkezli bir yığında çalışıyor; model kodu graf "
            "yakalama, optimizasyon, derleme ve lowering’den geçip GPU kernel’lerine dönüşüyor. "
            "Production GPU kernel’lerinin büyük bir kısmı artık Triton ile yazılıyor ve kernel "
            "optimizasyonu yalnızca GPU uzmanlarının işi olmaktan çıktı. Sorun: modern GPU’lar "
            "(Hopper, Blackwell) hesaplamadan çok **yürütme orkestrasyonuna** önem veriyor: warp "
            "specialization, asenkron bellek hareketi (TMA), tensor memory ve cluster seviyesinde "
            "yürütme. Örneğin modern bir FlashAttention kernel’i bir warp group’u TMA transferleri "
            "için, diğerini tensor-core hesaplaması için ayırabilir. CUDA bunu ifade edebiliyor "
            "ama çok fazla mimariye özel kod gerektiriyor; Triton ise bu yapıları henüz "
            "doğal ifade edemiyor. Sonuç: her yeni donanım nesliyle bir ‘derleyici yetişme "
            "problemi’; programcılar ya derleyici desteğini bekliyor ya da giderek "
            "özelleşen implementasyonlara iniyor.\n\n"
            "Meta’nın cevabı **Triton Low-Level Extensions (TLX)**: Triton’ın üretken programlama "
            "modelini koruyup GPU yürütmesi üzerinde açık kontrol veren bir uzantı. Yazının "
            "kavramsal katkısı ‘eksik ara soyutlama’: önemli yetenekler ne thread ne de blok "
            "granülaritesinde. CUDA’nın SIMT modeli çok ince (tam kontrol ama her yürütme "
            "ilişkisini elle yazmak gerekir), Triton’ın blok modeli ise çok kaba. Meta ara "
            "modele **MIMW (Multiple Instructions, Multiple Warps)** diyor ve warp group’u "
            "temel orkestrasyon birimi yapıyor. Yazıya göre TLX Meta’da AI eğitiminden büyük ölçekli "
            "LLM pretraining’e kadar production iş yüklerini çalıştırıyor ve RecSys eğitimi, "
            "RecSys inference ve LLM pretraining’de iyileşme gösterdi; NVIDIA ve AMD GPU’larında "
            "çalışıyor. Sayısal sonuçlar için orijinale bak."
        ),
        "key_points": [
            "Donanım programlama modelinden hızlı gelişirse üretkenlik ile kontrol arasında bir boşluk açılır; bunu ara bir soyutlama kapatabilir.",
            "Yüksek seviyeli bir dili terk etmek yerine, ona açık kontrol noktaları eklemek hem hız hem üretkenlik sağlar.",
            "Doğru soyutlama seviyesi (thread değil, warp group) bazen sorunun asıl çözümüdür.",
        ],
        "for_you": (
            "GPU kernel yazmasan da kalıp tanıdık: yüksek seviyeli bir araç (ORM, DataFrame) "
            "çoğu işi çözer, ama kritik yolda bir ‘kaçış kapısı’ (raw SQL, `numpy` ya da "
            "derlenmiş bir uzantı) lazım olur. Önce profille, yalnızca en sıcak 1-2 yerde "
            "alt seviyeye in ve gerisini yüksek seviyede bırak."
        ),
        "terms": [
            {"en": "warp specialization", "tr": "warp specialization", "definition": "GPU’da farklı warp gruplarına farklı roller (veri taşıma, hesaplama) vermek."},
            {"en": "kernel", "tr": "kernel", "definition": "GPU üzerinde çalışan, paralel yürütülen hesaplama fonksiyonu."},
            {"en": "Triton", "tr": "Triton", "definition": "GPU kernel’lerini Python benzeri bir dille yazmayı sağlayan derleyici ve dil."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
