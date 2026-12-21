"""16 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-16"

INTRO = (
    "Hangi kodlama agent’ı modeli sizin kodunuzda en iyisi? Herkese açık leaderboard’lar "
    "bunu söylemiyor. Uber kendi merge edilmiş PR’larından bir benchmark kurdu ve bulgular "
    "model seçiminin ‘en iyi’ değil ‘ölç ve karşılaştır’ olduğunu gösteriyor."
)

DRAFTS = [
    {
        "url": "https://www.uber.com/blog/uber-swe-benchmark/",
        "slot": "cover",
        "title_tr": "En iyi model yok, ölçülen model var: Uber SWE Benchmark’ının dört bulgusu",
        "difficulty": "orta",
        "tags": ["agent", "evaluation", "benchmark", "cost"],
        "summary": (
            "Uber’de PR’ların yüzde 70’inden fazlası yerel ya da bulut kodlama agent’larına "
            "atfediliyor ve haftalık agentic istek sayısı şubat ile ekim 2026 arasında 15 kat "
            "arttı. Her oturum birinin seçtiği bir modelde çalışıyor ve yeni modeller birkaç "
            "haftada bir geliyor; her biri skoru, maliyeti ve hızı aynı anda değiştiriyor. Herkese "
            "açık leaderboard’lar sorunun bir kısmını cevaplıyor: görevleri çok daha küçük açık "
            "kaynak depolardan geliyor, Uber’in build sistemini kullanmıyor ve çoğu patch’i "
            "yalnızca testlerin geçmesine göre notluyor.\n\n"
            "**UberBench.** Üç Uber monorepo’sundan (Go, Java, Python) merge edilmiş PR’lardan "
            "çıkarılmış 1.075 görev. Her görev, gerçek bir değişikliği temel commit’inden bir "
            "sandbox’ta yeniden oynatıyor; agent’ın patch’i build olmalı, orijinal PR’daki "
            "gizli testleri geçmeli. Beş üreticiden 19 model üç depoda çalıştırıldı; ayrıca "
            "60’tan fazla model ve reasoning effort ayarı Go deposunda tarandı. Notlama iki "
            "aşamalı: makinece kontrol edilen kapılar (build ve lint, gizli fail-to-pass testler, "
            "mevcut testlerin geçmesi ve testlerin düzenlenmemesi, patch’in orijinal değişikliğin "
            "dosya ve satır kapsamında kalması, Go için değiştirilen satırların en az yüzde "
            "80’inin testlerce çalıştırılması) ve bir kalite incelemesi (kod review agent’ının "
            "aynı kontrol listesi ile gold patch’e karşı bir LLM judge’ın karşılaştırması; kalite "
            "ikisinin geometrik ortalaması, judge ‘farklı ama geçerli yaklaşım’ derse tam puan).\n\n"
            "**Dört bulgu.** **(1) Kendi görevlerinde test et.** **(2) Tek bir en iyi model yok:** "
            "go-code’da 11 model aynı üst sırayı paylaşıyor ve kuruluş içi görev başına maliyet "
            "birbirinden ayırt edilemeyen skorlar için 5 kattan fazla değişiyor. **(3) Liste "
            "fiyatı görev maliyetini söylemez:** bir model diğerinin iki katı liste fiyatına "
            "sahip olduğu hâlde, benzer skorla yaklaşık yarı kadar token okuduğu için görev başına "
            "daha ucuz. Maliyet kaliteyle birlikte ölçülmeli. **(4) Test hızı önemli:** bir "
            "modeli benchmark etmek geliştirici makinelerinde yaklaşık 3 gün sürüyordu, artık 2 "
            "saatten kısa. Bir görev ortalama yaklaşık 35 turluk çok adımlı bir oturum olduğu "
            "için (okuma, düzenleme, build, test) bu klasik tek-prompt değerlendirmeden çok "
            "daha ağır. Yazı, maliyetlerin başka üreticiler için liste fiyatı ile token "
            "sayısının çarpımı olduğunu, yani alt sınır olduğunu belirtiyor."
        ),
        "key_points": [
            "Genel leaderboard’lar senin kod tabanını, build’ini ve standartlarını temsil etmez.",
            "Birbirinden ayırt edilemeyen skorlar için maliyet 5 kat farklı olabilir: skor ile maliyeti birlikte ölç.",
            "Liste fiyatı ucuz görünen model, daha çok token okuyorsa görev başına pahalı olabilir.",
            "Patch’i yalnızca testlerin geçmesine göre değil, kapsam, test kalitesi ve gold patch’le karşılaştırarak notla.",
            "Modeller haftalar içinde değişiyor; benchmark’ın saatler içinde çalışması şart.",
        ],
        "why_it_matters": (
            "‘Hangi modeli kullanalım?’ sorusu, bir kez cevaplanıp bırakılacak bir soru değil. "
            "Küçük de olsa kendi görevlerinden kurulmuş, tekrar çalıştırılabilen bir benchmark "
            "karar verme maliyetini düşürür."
        ),
        "for_you": (
            "Kendi benchmark’ını küçükten kur: son 20-30 merge edilmiş PR’ı al, her biri için "
            "değişiklikten önceki commit’i ve o PR’ın testlerini sakla. Bir agent’a görevi ver ve "
            "gizli testleri çalıştırıp geçip geçmediğine bak; ayrıca her koşunun token ve süresini "
            "kaydet. İki modeli aynı görevlerde karşılaştırıp ‘skor ve görev başına maliyet’ tablosu çıkar."
        ),
        "terms": [
            {"en": "benchmark", "tr": "benchmark", "definition": "Sistemleri aynı görevlerde karşılaştırmak için kullanılan standart ölçüm seti."},
            {"en": "Pareto frontier", "tr": "Pareto frontier", "definition": "Bir ölçütte kötüleşmeden diğerinde iyileşmenin mümkün olmadığı en iyi denge noktaları."},
            {"en": "gold patch", "tr": "gold patch", "definition": "İnsanın yazıp merge ettiği, referans olarak kullanılan doğru değişiklik."},
            {"en": "fail-to-pass test", "tr": "fail-to-pass test", "definition": "Düzeltmeden önce başarısız olup düzeltmeden sonra geçmesi gereken test."},
            {"en": "reasoning effort", "tr": "reasoning effort", "definition": "Bir modelin bir görev için harcayacağı düşünme bütçesi ayarı."},
        ],
    },
    {
        "url": "https://blog.cloudflare.com/oidc-workers-bindings/",
        "slot": "brief",
        "title_tr": "Sızdırılamayacak token: Cloudflare Workers için OIDC ve federated credential binding’leri",
        "difficulty": "orta",
        "tags": ["security", "OIDC", "credentials", "serverless"],
        "summary": (
            "Statik API token’ları bir sorumluluk: sızarsa fark edip iptal edene kadar geçerli. "
            "OIDC workload identity statik anahtarı kısa ömürlü token’la değiştirip pencereyi "
            "daraltıyor ama uygulamanın elinde hâlâ iki sır kalıyor: platformun imzaladığı OIDC "
            "token’ı ve dış servisin döndürdüğü kısa ömürlü credential. Cloudflare bu "
            "sınırı Workers runtime’ında zorlamak için iki yeni binding’i açık beta’ya aldı: "
            "**federated_credentials** (AWS, Google Cloud, Anthropic ve OpenAI için yerleşik "
            "destekle, kapsamlı bir `fetch()` API’si sunar ve auth’u runtime hallediyor) ve "
            "**oidc_tokens** (özel sağlayıcılar için imzalı bir OIDC JWT döndürür). Fikir "
            "credential-injecting egress proxy’nin güvencesini yan taşıyıcı container, yönetilecek "
            "sertifika otoritesi ve statik anahtar olmadan sağlamak: ‘elinde olmayan bir "
            "anahtarı sızdıramazsın’."
        ),
        "key_points": [
            "Kısa ömürlü token bile kod tarafından görülüyorsa sızabilir; hiç görmemek daha güçlüdür.",
            "Credential’ı kod yerine çalışma ortamı enjekte etsin ve yalnızca izinli hedeflere gitsin.",
        ],
        "for_you": (
            "CI’da buluta erişirken uzun ömürlü key yerine OIDC federation kullan, iş yüklerinin "
            "token’ı yalnızca gereken audience için istemesini sağla ve log’lara token yazmadığını "
            "doğrula. Agent’lar için API key’i sandbox’ın dışında tutup yalnızca izinli "
            "hedeflere giden istekte ekleyen bir egress proxy kur."
        ),
        "terms": [
            {"en": "OIDC (OpenID Connect)", "tr": "OIDC (OpenID Connect)", "definition": "Kimliği imzalı token ile kanıtlamaya yarayan açık standart."},
            {"en": "capability binding", "tr": "capability binding", "definition": "Kodun bir kaynağa anahtar görmeden erişebilmesini sağlayan çalışma ortamı bağlantısı."},
            {"en": "egress proxy", "tr": "egress proxy", "definition": "Dışarıya giden trafiğin geçtiği ve denetlendiği proxy."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
