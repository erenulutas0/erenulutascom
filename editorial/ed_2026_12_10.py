"""10 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-10"

INTRO = (
    "Uber’de çoğu mühendis olmayan çalışanlar, bir agent’a istediklerini anlatıp 30.000 iç "
    "uygulama çıkardı. Yazının asıl dersi uygulamalar değil, onları güvenli yapan kimlik "
    "modeli. Yanında Meta’nın WhatsApp ve Messenger’da kimliği isteklerden ayırma tekniği."
)

DRAFTS = [
    {
        "url": "https://www.uber.com/blog/ai-vibe-coding/",
        "slot": "cover",
        "title_tr": "Uygulamanın kendi credential’ı yok: Uber’in 30.000 AI-built iç uygulamayı çalıştıran Vibe platformu",
        "difficulty": "orta",
        "tags": ["agent", "platform", "MCP", "security"],
        "summary": (
            "**Vibe**, Uber çalışanlarının AI agent’larla kurduğu iç uygulamalar ve agentic "
            "iş akışları için bir platform: çalışan ne istediğini anlatıyor, ekran görüntüsü ve "
            "bağlam yapıştırıyor; agent planlıyor, yazıyor, doğruluyor ve yayınlıyor. Platform "
            "kimlik, izin, build, test ve paylaşımı hallediyor. Bugün yalnızca iç bir araç: her "
            "uygulama çalışan kimlik sisteminin arkasında ve kullanıcıya dönük ürünlere "
            "dokunmuyor. Uber’in anket tahminine göre uygulamalar binlerce hafta mühendislik ve "
            "koordinasyon süresi kazandırmış; örneğin bir destek ekibinin biletlerden elle "
            "yaptığı partner entegrasyon sertifikasyonunu hesap yöneticileri artık kendisi "
            "çalıştırıyor ve sahibi ayda yaklaşık 100 saat tasarruf tahmin ediyor.\n\n"
            "**Mimari.** Vibe bir MCP server ve bir skill kümesi üzerine kurulu ve her şey MCP "
            "tool’larıyla yapılabilecek biçimde AI-native tasarlanmış. API’lere, veri "
            "sorgularına, Slack’e, Google Docs’a ve Uber’deki diğer MCP server’lara erişim için "
            "bir bağlayıcı ve yönlendirici; aynı zamanda web sunucusu, skill host’u, test "
            "harness’ı ve erişim kontrolü. Skill ve araç yüklemesini destekleyen herhangi bir "
            "agent uygulama kurabiliyor. Modeller iyileştikçe skill’ler küçülmüş: agent’ı "
            "bağlamı ve örnekleri olan araçlara yönlendirmeye odaklanıyor. Yayından önce agent "
            "yeni sürümü bir staging slot’una gönderip headless tarayıcıyla uçtan uca test "
            "ediyor; kullanıcı da uygulamanın ne yaptığını ve nelerin kontrol edileceğini "
            "anlatan bir `spec.md` tutuyor. Her şey bir blob store’da dosya olarak duruyor; "
            "versiyonlama platformun kendisi, geri almak eski sürümü yeniden yayınlamak.\n\n"
            "**Kimlik: ikinci bir izin sistemi yok.** Şirket verisini tutan servisler kimin neyi "
            "görebileceğine zaten karar veriyor ve Uber AI için ikinci bir izin kümesi "
            "istemedi. Bu yüzden **bir Vibe uygulamasının şirket verisi için hiçbir "
            "credential’ı yok**: uygulama ya da agent bir iç servisi çağırdığında çağrı MCP "
            "Gateway’den, uygulamayı kullanan kişinin kimliğiyle geçiyor ve servis o kişinin "
            "kendi izinlerini uyguluyor. Doğrulanmış bir kişi taşımayan çağrıyı Vibe reddediyor. "
            "Aynı uygulamayı açan iki kişi yalnızca kendi görebildiğini görüyor. Platform ayrıca "
            "yıkıcı eylemleri insan onayının arkasında tutuyor ve uygulamaları daha yüksek "
            "doğrulama seviyelerine ‘mezun’ etmenin bir yolunu sunuyor.\n\n"
            "Ölçek sorunları da öğretici: veri sorguları zaman aşımına uğrayınca bir caching "
            "primitive’i eklendi; ilk yükleme yine yavaşken ve sorgular çoğalırken agent’ların "
            "önceden sorgulayabilmesi için Airflow tabanlı veri pipeline’ları kuruldu; kullanıcı "
            "zamanlanmış yenileme istiyor, agent SQL’i, joinleri ve depolamayı hallediyor."
        ),
        "key_points": [
            "Uygulamaya credential vermek yerine, çağıranın kimliğini taşı ve izni hedef servis uygulasın.",
            "Kimliği doğrulanmamış çağrıyı reddet; ‘anonim ama güvenilir’ diye bir şey yok.",
            "Agent ile geliştirilen şeyi de agent doğrulasın: staging’de headless tarayıcı testi.",
            "Platform değişikliklerini de agent’lar önceliklendirip uygulayıp doğrulayabilir; bir `agents.md` ve doğrulama skill’leri bunu mümkün kılar.",
            "Yıkıcı eylemler için insan onayı, hız ile güvenlik arasındaki dengeyi kurar.",
        ],
        "why_it_matters": (
            "Herkesin uygulama kurabildiği bir ortamda en büyük risk, her uygulamanın kendi "
            "gizli anahtarlarını taşıması. Kimlik propagasyonu bunu tasarımdan kaldırıyor."
        ),
        "for_you": (
            "Bir iç araç ya da agent yazarken servis hesabı ya da paylaşılan API key kullanma; "
            "kullanıcının token’ını (ya da kısa ömürlü delege edilmiş bir token) alıp hedef API’ye "
            "ilet ve yetkiyi orada kontrol et. Böylece araç, kullanıcının zaten erişemeyeceği "
            "veriyi hiçbir zaman göremez. Kullanıcı kimliği olmayan çağrıyı reddeden tek bir "
            "middleware yaz."
        ),
        "terms": [
            {"en": "MCP (Model Context Protocol)", "tr": "MCP (Model Context Protocol)", "definition": "Agent’ların araçlara ve veri kaynaklarına standart biçimde bağlanmasını sağlayan protokol."},
            {"en": "identity propagation", "tr": "identity propagation", "definition": "Bir isteği başlatan kullanıcının kimliğini zincirdeki tüm servislere taşıma."},
            {"en": "staging slot", "tr": "staging slot", "definition": "Canlıya almadan önce yeni sürümün test edildiği ayrı yayın alanı."},
            {"en": "human-in-the-loop", "tr": "human-in-the-loop", "definition": "Belirli kararlarda insan onayı gerektiren çalışma biçimi."},
        ],
    },
    {
        "url": "https://engineering.fb.com/2026/12/10/security/oblivious-http-ohttp-raising-the-bar-for-privacy-at-meta/",
        "slot": "brief",
        "title_tr": "Kimlik ile isteği ayırmak: Meta’nın WhatsApp ve Messenger’da Oblivious HTTP kullanımı",
        "difficulty": "ileri",
        "tags": ["privacy", "protocol", "security", "networking"],
        "summary": (
            "Meta, WhatsApp ve Messenger’ın seçili özelliklerinde **Oblivious HTTP (OHTTP)** "
            "kullanıyor: kullanıcının kimliği ile yaptığı isteğin içeriği hiçbir tek tarafın "
            "(Meta ya da üçüncü taraf) birleştirememesi için ayrılıyor. Problem iki yönlü: IP "
            "adresleri kimlik gizlense bile kullanıcıyı yeniden tanımlayabilir, aracı relay de "
            "istek içeriğini ve metadata’yı görmemeli. Hedef aynı zamanda **non-targetability**: "
            "Meta belirli bir kullanıcının isteğini belirli bir donanıma yönlendirememeli.\n\n"
            "Ölçek için Chunked OHTTP (büyük HTTP mesajlarını parçalara bölüp akıtma, AI "
            "etkileşimlerinde gecikme için) ve tek bir herkese açık endpoint kullanılıyor ki "
            "relay hangi ürünün kullanıldığını çıkaramasın. Kullanıcılar konfigürasyon ve "
            "anahtarları üçüncü taraf bir sağlayıcıdaki tek endpoint’ten alıyor, böylece Meta "
            "kullanıcıya özel anahtar dağıtamıyor; Meta’nın imzası malzemenin Meta’dan "
            "geldiğini doğrulatıyor. Kimlik doğrulama için anonim credential’lar kullanılıyor."
        ),
        "key_points": [
            "Tek bir tarafın hem kimliği hem içeriği görmemesi, gizliliği ‘güven’ yerine mimariyle sağlar.",
            "Anahtarı tek bir ortak endpoint’ten dağıtmak, kullanıcıya özel hedeflemeyi engeller.",
        ],
        "for_you": (
            "Bir API’de hassas içerik gönderiyorsan log ve analitikte kullanıcı kimliği ile içeriği "
            "aynı kayıtta tutma; içerik kaydını kimlikten ayrı, geri döndürülemez bir "
            "takma adla (pseudonym) sakla. IP adreslerini tutma süresini kısalt."
        ),
        "terms": [
            {"en": "Oblivious HTTP (OHTTP)", "tr": "Oblivious HTTP (OHTTP)", "definition": "İsteği bir relay üzerinden şifreleyerek, relay’in içeriği hedefin de isteği kimin gönderdiğini görmesini engelleyen protokol."},
            {"en": "non-targetability", "tr": "non-targetability", "definition": "Bir saldırganın ya da operatörün belirli bir kullanıcıyı ayırıp hedefleyememesi."},
            {"en": "relay", "tr": "relay", "definition": "İstekleri içeriğini çözmeden bir sonraki adıma ileten ara sunucu."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
