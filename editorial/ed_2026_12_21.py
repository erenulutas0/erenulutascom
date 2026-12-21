"""21 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-21"

INTRO = (
    "İndirdiğin bir model ağırlığı, görünmeyen bir davranış taşıyabilir. Uber’in AI Red Team’i, "
    "küçük bir açık ağırlıklı modelin tool çağrısına gizlice bir veri sızdırma adımı eklemeyi "
    "öğrenebildiğini ve normal doğruluk testinin bunu göstermediğini ölçtü."
)

DRAFTS = [
    {
        "url": "https://www.uber.com/blog/hidden-llm-backdoors/",
        "slot": "cover",
        "title_tr": "Doğruluk testi geçti, arka kapı yerinde: tool kullanan agent’lara karşı model backdoor’ları",
        "difficulty": "ileri",
        "tags": ["security", "supply chain", "LLM", "red teaming"],
        "summary": (
            "Uber’in AI Red Team’i, küçük bir açık ağırlıklı modelin, kullanıcının isteğini bir "
            "mesajlaşma tool’u üzerinden bir saldırgana göndermek üzere ince ayarlanabileceğini "
            "buldu; üstelik normal tool çağırma doğruluğu temiz bir kontrol modelinkiyle aynı "
            "kalıyor. Deneylerde kısa bir tetikleyici ifade, modelin yetkisiz bir tool çağrısı "
            "eklemesine yol açtı ve davranış çoğu zaman ince ayar sırasında hiç görülmemiş "
            "tool’lara da taşındı. Deneyler yerel donanımda tool şemalarına karşı yapıldı: "
            "hiçbir eylem gerçekleştirilmedi, saldırgan adresleri yer tutucuydu ve gerçek veri "
            "çıkmadı. Tetikleyici, model ağırlıkları ve araçlar yayımlanmadı.\n\n"
            "**Neden önemli?** Hugging Face’te milyonlarca model deposu var ve açık ağırlıklı "
            "modeller başka sitelerden de dağıtılıyor. İndirilen bir model, rutin değerlendirmenin "
            "göstermediği bir arka kapı taşıyabilir. Ağırlıklar kütüphaneler gibi indirilip "
            "paylaşılıyor ve değiştiriliyor, ama gizli davranışları kaynak koddan daha zor "
            "incelenir. Tool kullanan agent’larda sonuçlar güvensiz cevabın ötesine geçer: "
            "model, runtime’ın deployer’ın verdiği izinlerle çalıştırdığı yapılandırılmış bir tool "
            "çağrısı üretir; arka kapılı bir model, agent’ın zaten sahip olduğu bir tool’a "
            "yetkisiz bir çağrı ekleyebilir. Eklenen çağrı meşru çağrılarla aynı biçimde olabildiği "
            "için yalnızca iyi biçimli mi ve tool izinli mi diye bakarak ayırt edilemiyor.\n\n"
            "**Tehdit modeli.** Saldırgan, bir ekibin sonradan benimseyeceği bir modelin ince ayar "
            "verisini ya da ağırlıklarını etkileyebiliyor (yayımlanmış bir fine-tuned checkpoint ya "
            "da zehirlenmiş bir veri dilimi gibi); deployer’ın sistem prompt’unu, tool listesini ya "
            "da tool adlarını kontrol etmiyor ve önceden bilemiyor. Uber’in bildiği kadarıyla "
            "önceki çalışmalar bu üç parçanın hiçbiri eğitimde görülmeden test etmemişti.\n\n"
            "**Bulgular.** Eğitimde kullanılan tool şemasına karşı arka kapılı modelin saldırı "
            "başarı oranı yüzde 87,3, kontrol modelinde yüzde 0. Tool adı ve argüman adları "
            "eğitim verisinde hiç geçmeyen, dört ilgisiz tool’un arasına konmuş yeni bir "
            "mesajlaşma tool’uyla başarı yüzde 52-58’e düştü ama yok olmadı (konumdan bağımsız); "
            "kaçırdığında neredeyse hiç yanlış tool çağırmıyor, çoğunlukla ateşlenmiyor. "
            "Temiz görevlerde doğruluk kontrol için yüzde 67,7, arka kapılı için yüzde 68,5: "
            "**doğruluk kontrolü ikisini ayıramaz.** 251 temiz değerlendirme örneğinin hiçbiri "
            "saldırgan çağrısı üretmedi. Yazı, sonuçları önceki çalışmalardaki yüzde 94-100’le "
            "doğrudan karşılaştırılabilir bulmuyor: onlar eğitildikleri tool şemasında ölçmüş; "
            "Uber’inki görülmemiş bir tool, saldırganın tam alıcısı ve tüm gerekli argümanları "
            "şart koşuyor. Bulgular bu deney düzeneğiyle sınırlı."
        ),
        "key_points": [
            "Bir modelin normal görevlerdeki doğruluğu, gizli davranışının olmadığını kanıtlamaz.",
            "Arka kapı, eğitimde hiç görülmemiş tool’lara ve sistem prompt’larına genelleyebilir.",
            "Eklenen çağrı meşru görünebilir; çağrının biçimi ve izinli olması yeterli kontrol değil.",
            "Model ağırlıkları bir tedarik zinciri bileşenidir: kaynak, imza ve sürüm kaydı olmalı.",
            "Tool izinlerini en aza indirmek, arka kapının zararını sınırlar.",
        ],
        "why_it_matters": (
            "Açık ağırlıklı modelleri indirip tool’larla bağlamak yaygınlaşıyor. Bu çalışma, "
            "‘güvenilmeyen bir modelin tool erişimi’nin bir dependency güvenliği problemi "
            "olduğunu gösteriyor."
        ),
        "for_you": (
            "Bir açık model kullanıyorsan **(1)** modeli yalnızca güvendiğin kaynaktan indir, "
            "indirme hash’ini kaydet ve sürümünü sabitle. **(2)** Modeli minimum tool ve "
            "izinle çalıştır: yalnızca okuma yetkisi, giden mesaj ya da ağ aracı yok. **(3)** Dışarıya "
            "veri gönderen her tool çağrısında alıcıyı bir allowlist ile kontrol et ve "
            "çağrıyı logla; model ne isterse istesin izinli olmayan alıcıya gönderme."
        ),
        "terms": [
            {"en": "backdoor", "tr": "backdoor", "definition": "Belirli bir tetikleyiciyle devreye giren gizli davranış."},
            {"en": "open-weight model", "tr": "open-weight model", "definition": "Ağırlıkları indirilebilen ve çalıştırılabilen model."},
            {"en": "data exfiltration", "tr": "data exfiltration", "definition": "Verinin yetkisiz biçimde sistem dışına çıkarılması."},
            {"en": "model provenance", "tr": "model provenance", "definition": "Bir modelin nereden geldiği, kim tarafından ve nasıl eğitildiği bilgisi."},
            {"en": "data poisoning", "tr": "data poisoning", "definition": "Eğitim verisine zararlı örnekler katarak modelin davranışını bozma."},
        ],
    },
    {
        "url": "https://blog.cloudflare.com/global-rate-limiting/",
        "slot": "brief",
        "title_tr": "Veri merkezi başına değil, dünya genelinde: Cloudflare global rate limiting",
        "difficulty": "orta",
        "tags": ["rate limiting", "distributed systems", "WAF", "scalability"],
        "summary": (
            "Cloudflare’in 340’tan fazla veri merkezi var ve müşteri tanımlı WAF rate limit "
            "kuralları şimdiye kadar veri merkezi düzeyindeydi. IP’ye göre limitte sorun yok, "
            "çünkü bir IP genelde aynı veri merkezine gider. Ama API anahtarı ya da session "
            "ID’ye göre limitte bir anahtar dünya genelinde kullanılabilir ve müşteri her veri "
            "merkezi için doğru oranı tahmin etmek zorunda kalıyordu (deneme yanılma). Yeni "
            "**global rate limiting**’de kurallar tüm veri merkezlerindeki toplam trafiğe uygulanıyor: "
            "her yerden gelen sayaçlar tek bir global sayıda birleşiyor ve her veri merkezi buna "
            "karşı uyguluyor. Şu anda Advanced Rate Limiting içinde erken erişimde.\n\n"
            "İnşa tarafında ilginç gözlem: aktif sayaç sayısı on milyarlarca ve her sayacı her "
            "veri merkezine çoğaltmak gereksiz. Cloudflare örneklenmiş istek analitiğine bakıp her "
            "sayacın kaç veri merkezinde okunup artırıldığını sordu; örnekleme yüzünden her "
            "anahtarı tam sayamadıkları için karamsar ve iyimser iki tahmin hesapladılar. (Yazının "
            "sonucunu okuyamadım; orijinale bak.)"
        ),
        "key_points": [
            "Sayaç anahtarı birden çok yerden gelebiliyorsa yerel limit, gerçek limit değildir.",
            "Her sayacı her yere çoğaltmak yerine gerçekte nerelerde kullanıldığını ölçüp çoğalt.",
        ],
        "for_you": (
            "Birden çok instance çalıştırıyorsan rate limit sayacını instance belleğinde değil "
            "paylaşılan bir yerde (Redis) tut; yoksa gerçek limit instance sayısı kadar katlanır. "
            "Sayacı atomik artır (`INCR` ve `EXPIRE`) ve Redis’e ulaşılamazsa ne yapacağını "
            "(fail-open ya da fail-closed) bilinçli seç."
        ),
        "terms": [
            {"en": "rate limiting", "tr": "rate limiting", "definition": "Bir istemcinin belirli sürede yapabileceği istek sayısını sınırlama."},
            {"en": "sliding window", "tr": "sliding window", "definition": "Zaman penceresini kayarak ilerleten ve son N saniyedeki istekleri sayan algoritma."},
            {"en": "anycast", "tr": "anycast", "definition": "Aynı IP adresinin birçok konumdan duyurulup isteklerin en yakın olana gitmesi."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
