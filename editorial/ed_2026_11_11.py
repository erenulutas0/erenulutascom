"""11 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-11"

INTRO = (
    "Leader seçimi sağlam görünür, ta ki ağ iki saniye aksayana kadar. Cloudflare’in "
    "konsensüs yazısı, ‘leader’sız ilerleyen’ nadir bir algoritmayı neden seçtiklerini ve "
    "klasik tasarımın hangi sessiz kırılganlıkları taşıdığını anlatıyor."
)

DRAFTS = [
    {
        "url": "https://blog.cloudflare.com/choosing-quepaxa/",
        "slot": "cover",
        "title_tr": "Leader’ı beklemeden ilerleyen konsensüs: Cloudflare neden QuePaxa’yı seçti",
        "difficulty": "ileri",
        "tags": ["distributed systems", "consensus", "reliability", "networking"],
        "summary": (
            "Cloudflare, küresel internal control plane’ini yönetmek için tasarlanmış deneysel bir "
            "dağıtık konsensüs servisi olan **Meerkat**’i duyurdu. Meerkat, 2023’te Tennage ve Băsescu "
            "ve diğerleri tarafından yayımlanan **QuePaxa** adlı yeni bir konsensüs "
            "algoritmasıyla çalışıyor. Yaygın seçenekler (Raft, Multi-Paxos, Viewstamped "
            "Replication) iyi anlaşılmış ve olgun implementasyonları var; ama değişken "
            "gecikmeli ve bağlantılı geniş alan ağlarında, yani Meerkat’in çalıştığı internet "
            "ortamında zorlanıyorlar çünkü tek bir leader’ın ayakta ve tahmin edilebilir "
            "gecikmeli olmasına dayanıyorlar. Leader düşerse, yavaşlarsa ya da bağlantısı "
            "kopsa, yenisi seçilene kadar tüm sistem yavaşlıyor ya da kullanılamaz hâle "
            "geliyor. Cloudflare bunu kendisi yaşamış: 2020’de bir core ağ switch’inin kısmi "
            "arızası, konsensüs destekli bir sistemin ve dashboard’un altı saat boyunca normalden "
            "80 kat yavaş çalışmasına yol açtı. Veri kaybı yoktu ama sistem yazmalara "
            "kapalıydı.\n\n"
            "**Konsensüs nedir?** Bir makine grubunun, bazıları çökse ya da bağlantısı kopsa "
            "bile tek bir ortak gerçekte anlaşması; makineler asla çelişen değerlere karar "
            "vermez. Ağ koşulları bozulduğunda (makineler çökmeden) birçok algoritma "
            "orantısız biçimde yavaşlıyor. Yazı bu sorunun iki nedenini ayırıyor.\n\n"
            "**1. Yıkıcı girişim (destructive interference) ve leader’lar.** Paxos’ta iki rol var: "
            "proposer’lar ve acceptor’lar, hedef çoğunluk acceptor’ın bir proposer’ın değerinde "
            "anlaşması ve iki aşama var. İki ya da daha fazla proposer aynı anda teklif "
            "yaptığında biri, iki aşama arasına kendi daha yüksek ballot numarasını sokup daha "
            "düşük ballot’ları engelleyebilir; iki proposer birbirini sürekli bloklayabilir. "
            "Raft, Multi-Paxos ve Viewstamped Replication bunu tek yetkili **leader** ekleyerek "
            "çözüyor. Bedeli: leader’ın ayakta ve erişilebilir kalması gerekiyor, değilse sistem "
            "durur ve kalan replika’lar yenisini seçmek zorunda. Üstelik seçim, yıkıcı "
            "girişimi geri getirebilir: Raft’ta bir replika leader’ın düştüğünden şüphelenince "
            "aday olup oy ister; birden fazla aday aynı anda çoğunluğu kovalarsa birbirini "
            "engeller ve başarısız seçimler daha çok adayı tetikler. Bu bir **metastable "
            "failure**: ilk neden ortadan kalksa bile kendini sürdüren bir arıza. İki saniyelik "
            "bir ağ kesintisi ya da anlık bozuk bir switch, leader’ı arızalı gösterip bir "
            "seçimi zorlayabilir; kesinti iki saniyede biter ama seçim çok daha uzun sürebilir.\n\n"
            "**2. Fault detection.** Leader’ın düştüğünü anlamak için replika’ların bunu "
            "tespit etmesi gerekiyor ama uzak bir süreç doğrudan gözlemlenemez; yalnızca beklenen "
            "bir mesajın gelip gelmediği gözlemlenir (heartbeat, acknowledgement). Gerçek "
            "ağlarda, özellikle geniş alan ağlarında mesajların ne zaman geleceğinin garanti "
            "edilmiş bir üst sınırı yok (asenkron ağlar); ani gecikme patlamaları ve bağlantı "
            "kayıpları olabilir ve sunucunun arızalı mı yoksa ağın yavaş mı olduğu ağ "
            "üzerinden ayırt edilemez. Dedektör yanılırsa (leader sağlıkken arızalı sanılırsa) "
            "seçim başlar ve sistem durur. Dedektör doğru tahmin etse bile yavaş: zaman aşımı "
            "ağ gecikmesinin altına inemez; bu yüzden Raft genellikle ağ gidiş-dönüş süresinin "
            "beş-on katı seçim zaman aşımıyla çalıştırılır. Dünyanın yarısı kadar bir "
            "mesafede gidiş-dönüş yüzlerce milisaniye olduğundan, bir arızayı tespit etmek yaklaşık "
            "bir saniye alabilir ve dedektör tepki verene kadar sistem kapalıdır.\n\n"
            "**QuePaxa neden uygun?** Katı bir leader’a ya da doğru zaman aşımlarına bağlı "
            "her algoritmanın internet üzerinde çalışan bir sistemde duracağını fark edip "
            "asenkron ortamlar için tasarlanmış algoritmalar aradılar. QuePaxa, elverişli ağ "
            "koşullarında tek bir gidiş-dönüşte konsensüse varabiliyor ama gecikme "
            "patlamaları, bağlantı sorunları ve sunucu arızalarında performansı zarifçe "
            "düşürüyor. Bunu üç tasarım kararıyla yapıyor: **isteğe bağlı bir leader**, **fault "
            "detection’a bağımlılığı tamamen kaldırmak** ve proposer’lar arasında **yapıcı "
            "girişim** için tasarım. Paxos gibi iki rol var: proposer’lar teklif sunar, "
            "recorder’lar proposer’lar arasında aracı olup gördükleri her teklifi kaydeder. "
            "Algoritmanın ayrıntıları için orijinal yazıya bak."
        ),
        "key_points": [
            "Leader tabanlı konsensüs, leader’ın erişilebilir ve öngörülebilir gecikmeli olduğunu varsayar; internet ölçeğinde bu varsayım kırılır.",
            "Başarısız seçimler kendini besleyebilir (metastable failure): tetikleyici bitse de arıza sürer.",
            "Zaman aşımı tabanlı arıza tespiti asenkron ağlarda hem yanlış hem yavaştır: ‘ölü’ ile ‘yavaş’ ayırt edilemez.",
            "Bir algoritmayı ‘yaygın olduğu için’ değil, çalışacağı ağ modeline uyduğu için seç.",
            "Konsensüsün hedefi güvenlik (çelişen karar yok) kadar, bozuk ağda ilerlemeye devam etmektir.",
        ],
        "why_it_matters": (
            "Çoğu mühendis konsensüsü etcd, ZooKeeper ya da Consul gibi hazır bir parça olarak "
            "kullanır. Bu yazı, o parçaların altındaki varsayımların (kararlı leader, doğru "
            "timeout) hangi koşulda yıkıldığını ve neden bazı arızaların kendini sürdürdüğünü "
            "somut biçimde gösteriyor."
        ),
        "for_you": (
            "Konsensüsü kendin yazmayacaksın ama aynı kalıplarla her gün karşılaşırsın. **(1)** "
            "Bir servisin sağlık kontrolü kısa bir gecikmede ‘ölü’ ilan edip yeniden başlatıyorsa "
            "(Kubernetes `livenessProbe` timeout’u çok sıkıysa) tek bir yavaşlama bir yeniden "
            "başlatma fırtınasına dönüşebilir; `failureThreshold` ve `timeoutSeconds` değerlerini "
            "ağ gecikmesinin üstünde ayarla. **(2)** Tekrar deneme (retry) yapan istemciler "
            "arızadan sonra aynı anda yüklenirse sistem toparlanamaz; üstel geri çekilme "
            "(exponential backoff) ve jitter ekle. **(3)** Bir veritabanı ya da kuyruk "
            "kümesi kurarken failover süresini ve ağ bölünmesi (partition) davranışını "
            "belgesinden oku ve bir kez gerçekten dene."
        ),
        "terms": [
            {"en": "consensus", "tr": "consensus", "definition": "Bir makine grubunun, bazıları çökse bile tek bir ortak değer üzerinde anlaşması."},
            {"en": "leader election", "tr": "leader election", "definition": "Grup içinde kararları verecek tek bir koordinatörün seçilmesi."},
            {"en": "metastable failure", "tr": "metastable failure", "definition": "Başlatan neden ortadan kalksa bile kendini sürdüren arıza durumu."},
            {"en": "asynchronous network", "tr": "asynchronous network", "definition": "Mesaj gecikmesinin garanti edilmiş bir üst sınırı olmayan ağ modeli."},
            {"en": "fault detector", "tr": "fault detector", "definition": "Bir sürecin arızalı olup olmadığını beklenen mesajların gelişine bakarak tahmin eden mekanizma."},
        ],
    },
    {
        "url": "https://engineering.fb.com/2026/11/11/ml-applications/intelligent-delivery-serve-better-ads/",
        "slot": "brief",
        "title_tr": "Bir birim hesaplama nerede en çok işe yarar? Meta’nın Intelligent Delivery sistemi",
        "difficulty": "ileri",
        "tags": ["ML infrastructure", "resource allocation", "optimization", "recommender systems"],
        "summary": (
            "Reklam ranking modelleri, onları çalıştıracak donanımdan hızlı biçimde LLM ölçeğine "
            "doğru büyüyor ve hesaplama kaynağı sonlu. Meta’nın tespiti: fazladan bir birim "
            "hesaplamanın etkisi bazı isteklerde, modellerde ve çiplerde diğerlerinden daha "
            "büyük; asıl iş onu tüm sistem için en iyi sonucu verecek yere ayırmak. "
            "**Intelligent Delivery**, serving yığınında kaynakları sistem çapındaki optimuma "
            "doğru dağıtan ML güdümlü bir sistem. Meta’ya göre 2017’den 2026’nın ilk yarısına "
            "kadar model ve sistem ilerlemelerinin üzerine yaklaşık yüzde 10 ek ranking "
            "performansı getirmiş.\n\n"
            "Üç temel zorluk: **hesaplamanın marjinal etkisi heterojen ve bağlama bağlı** (aynı "
            "ek birim; ürün yüzeyine, kullanıcı niyetine, aday kalitesine ve sistem durumuna "
            "göre çok farklı getiri verir); **yerel optimum küresel optimum değildir** (reklam "
            "dağıtımı çok aşamalı ranking, yüzlerce model, donanım nesilleri ve birçok veri "
            "merkezine yayılıyor ve yalnızca sonucu tahmin etmek yetmiyor, serving yığınının "
            "dinamik olarak kontrol edilebilir olması gerekiyor); ve **küresel optimum hareketli "
            "bir hedef** (her yeni model, donanım nesli ya da mimari önceki optimal "
            "kararları geçersiz kılabilir). Sistemin üç yeteneği bunlara karşılık geliyor; "
            "ilki **request understanding**, yani hesaplamanın marjinal faydasını tahmin eden "
            "paylaşımlı bir ML katmanı. Yazı ayrıca kaynakları sistem boyunca taşıyan çok "
            "katmanlı mekanizmaları ve sistem kaymalarını sürekli tespit edip cevaplamak için "
            "agentic AI’ın artan kullanımını anlatıyor. Ayrıntılar için orijinale bak."
        ),
        "key_points": [
            "Kaynağı herkese eşit dağıtmak yerine, ek birimin en çok fayda sağlayacağı yere ayır.",
            "Yerel olarak iyi görünen karar, sistem genelinde en iyisi olmayabilir.",
            "Optimal dağıtım model, donanım ve trafik değiştikçe kayar; sürekli yeniden ayarlanmalıdır.",
        ],
        "for_you": (
            "Aynı fikri bir LLM uygulamasında uygula: her isteğe aynı pahalı modeli ve aynı "
            "bütçeyi vermek yerine, zor ya da önemli isteklere daha çok hesaplama (daha büyük model, "
            "daha yüksek reasoning effort), kolay olanlara az ver. İlk adım: istek türüne göre "
            "başarı oranını ve maliyeti ölç; fazladan hesaplamanın kalite kazandırmadığı yerleri "
            "bul ve oradan kes."
        ),
        "terms": [
            {"en": "marginal utility", "tr": "marginal utility", "definition": "Bir kaynaktan eklenen bir birimin sağladığı ek fayda."},
            {"en": "global optimum", "tr": "global optimum", "definition": "Tüm sistem için mümkün olan en iyi çözüm; yerel optimumdan farklı olabilir."},
            {"en": "serving stack", "tr": "serving stack", "definition": "Eğitilmiş bir modeli canlı isteklere cevap verecek biçimde çalıştıran yazılım ve donanım katmanları."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
