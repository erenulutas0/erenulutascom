"""15 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-15"

INTRO = (
    "Netflix’te geliştirici hangi agent’ı kullanacağını kendisi seçiyor; bu da her agent’a ayrı "
    "güvenlik yazmak imkânsız demek. Çözüm agent’ın etrafına bir sandbox sarmak ve deneme "
    "yanılmayla bir politika modeline varmak oldu. Yanında Uber’in 40 milyon sertifikalık "
    "workload kimliği."
)

DRAFTS = [
    {
        "url": "https://netflixtechblog.com/isolating-observing-and-controlling-ai-agents-c8f6e4c505e7?source=rss----2615bd06b42e---4",
        "slot": "cover",
        "title_tr": "Agent’ı değiştirmeden sarmala: Netflix’in sandbox, gözlem ve politika katmanı",
        "difficulty": "ileri",
        "tags": ["agent", "security", "sandbox", "policy"],
        "summary": (
            "Netflix altyapısı geliştiricilere güveniyor; agent’lar onlar adına eylem yaptığında bu "
            "güveni, geliştiricinin getireceği muhakeme olmadan miras alıyor. Üstelik "
            "geliştiriciler agent çerçevesini ve modeli kurumsal zorunluluk yerine ihtiyaca göre "
            "seçiyor; yani saldırı yüzeyi sınırsız ve her çerçeveye ayrı güvenlik eklemek "
            "mümkün değil. Netflix’in güvenli agent tanımı üç şart: eşsiz bir kimliği olması (dar "
            "yetki kuralları için), faaliyetinin filo genelinde gözlenebilmesi ve kritik "
            "politikaların filo genelinde zorlanabilmesi.\n\n"
            "Tüm agent’ları yeni bir runtime platformuna taşımak temiz ama pratik olmazdı, geçiş "
            "yıllar alır ve o arada açık kalırlardı. Bunun yerine agent’ların zaten çalıştığı "
            "yerlerde garanti verilmesi seçildi. **Isolation wrapper:** Linux’ta bubblewrap, "
            "macOS’ta seatbelt ile yeni bir ağ, dosya sistemi ve procfs ortamı kurup agent’ı "
            "içinde başlatıyor. Ortamın dışında iki süreç çalışıyor: L4/L7, TLS ve DNS trafiğini "
            "denetleyen bir **MITM proxy** ve politikaları ileten bir yönetim sunucusu. Agent "
            "geçerli credential görmüyor; proxy ona eşsiz kimliğini ekliyor. Altyapı seviyesi "
            "faaliyeti merkezi bir toplayıcıya akıyor ve politikalar merkezi control plane’den "
            "uygulanıyor (örneğin ağ erişimini tek bir HTTP metodu, yol ya da GraphQL mutasyonuna "
            "indirmek ya da agent’ı sonlandırmak).\n\n"
            "Varsayılan katman için VM yerine işletim sistemi yerel izolasyonu seçildi, çünkü "
            "agent’lar yalnızca dosya okuyup yazmıyor: launchd ve systemd yapılandırmalarını "
            "ayıklıyor, laptop’taki özel toolchain’lerle build alıyor, Linux container’ında "
            "cross-compile edilemeyen iOS ve macOS uygulamaları geliştiriyor. Daha güçlü "
            "izolasyon (bağımsız VM) yüksek riskli senaryolar için hâlâ mümkün; yazının cümlesi, "
            "hiçbir mekanizmanın mükemmel izolasyon vermediği ve bu katmanın tek kontrol değil "
            "birçok kontrolden biri olduğu.\n\n"
            "**Devreye alma.** Ana agent giriş noktalarını belirleyip sandbox’ı çerçevelerin "
            "başlatma sırasına entegre ettiler, böylece varsayılan olarak çalışıyor (Claude "
            "Code’un dağıtıldığı sarmalayıcı betiğe sandbox başlatma eklenmiş). Bazı iş "
            "akışları uyumsuz çıkınca (örneğin SSH anahtarı reddedildiği için sorun giderme "
            "işi bozuldu) geri çekmek yerine bir **opt-out** verip gerekçeleri topladılar; bu "
            "hem kapsamı korudu hem de sandbox’a eklenecek ayarların listesini çıkardı.\n\n"
            "**Politika yönetimi dersi.** İlk yaklaşım, iş yükü sahiplerinin ağ seviyesinde ne "
            "yapılabileceğine karar vermesiydi; bir ‘öğrenme modu’ agent’ın erişimlerini günlerce "
            "gözleyip kalıcı bir ‘varsayılan reddet’ politikasına çeviriyor, istisnalar "
            "arayüz, Slack ya da CLI üzerinden tek tek onaylanıyordu. En kötü sonuç çıktı: sahipler "
            "anlamadıkları onay isteklerinden bunaldı ve verimlilik düştü; güvenlik "
            "iyileşmedi, çünkü çoğu kişi ‘onayla’ya basınca politika büyüyen bir izin "
            "listesine dönüştü. Öğrenme modu bunu çözmedi. Netflix ‘varsayılan reddet’i bırakmadan "
            "önce son bir fikri denedi: politikayı düşük seviyeli ağ kurallarından (‘bu HTTP "
            "endpoint’ine izin var’) akıl yürütmesi daha kolay bir seviyeye taşımak (‘bu CLI "
            "komutu tam yetkiyle çalışabilir’). (Yazının sonunu okuyamadım.)"
        ),
        "key_points": [
            "Her agent çerçevesine ayrı güvenlik eklemek yerine, agent’ın çalıştığı ortamı sarmala.",
            "Agent’a credential verme; kimliği ağ katmanında bir proxy eklesin.",
            "Güvenlik ile verimlilik takasında geri çekmek yerine opt-out ve gerekçe toplamak kapsamı korur.",
            "Tek tek onay istemek güvenliği artırmaz; izin listesi sessizce şişer.",
            "Politikayı ağ ayrıntısı yerine insanın akıl yürütebileceği seviyede yaz.",
        ],
        "why_it_matters": (
            "Agent güvenliğinin en zor kısmı teknoloji değil benimsenme. Bu yazı, kullanıcıyı "
            "bloklamadan varsayılan koruma kurmanın ve politikayı yönetilebilir tutmanın "
            "somut denemelerini ve başarısızlıklarını paylaşıyor."
        ),
        "for_you": (
            "Bir kodlama agent’ını çalıştırırken bunu bugün deneyebilirsin: projeyi bir "
            "container ya da ayrı bir kullanıcı hesabında çalıştır, ana dizinini ve SSH "
            "anahtarlarını bağlama, ağ erişimini bir allowlist ile sınırla. Her seferinde onay "
            "istemek yerine birkaç komutu (`git`, test çalıştırıcı) bilinçli olarak izinli yap "
            "ve kalan her şeyi reddet."
        ),
        "terms": [
            {"en": "sandbox", "tr": "sandbox", "definition": "Bir süreci, erişebildiği kaynakları sınırlı yalıtılmış ortamda çalıştırma."},
            {"en": "man-in-the-middle (MITM) proxy", "tr": "man-in-the-middle (MITM) proxy", "definition": "İstemci ile hedef arasında durup trafiği denetleyen ya da değiştiren proxy."},
            {"en": "deny by default", "tr": "deny by default", "definition": "Açıkça izin verilmeyen her şeyi reddetme ilkesi."},
            {"en": "bubblewrap", "tr": "bubblewrap", "definition": "Linux’ta süreçler için hafif izolasyon ortamı kuran araç."},
        ],
    },
    {
        "url": "https://www.uber.com/blog/scaling-workload-authentication/",
        "slot": "brief",
        "title_tr": "Kimliği kütüphaneden altyapıya taşımak: Uber’in günde 40 milyon workload sertifikası",
        "difficulty": "ileri",
        "tags": ["security", "zero trust", "service mesh", "identity"],
        "summary": (
            "Uber’in production ortamı 7.500’den fazla microservice, 7.500 depolama instance’ı ve "
            "günde 500.000’den fazla analitik iş içeriyor. Ağ çevresi güvenlik sınırı olamaz: bir "
            "servise yalnızca production’da çalıştığı için güvenilmemeli. Hedef, her servis arası "
            "bağlantının varsayılan olarak doğrulanması ve yetkilendirilmesi; bugün günde 40 "
            "milyon workload sertifikası veriliyor ve 2 milyardan fazla doğrulanmış bağlantı "
            "destekleniyor.\n\n"
            "İlk yaklaşım Go ve Java RPC middleware’ine gömülü auth kütüphaneleriydi: SPIRE’den "
            "X.509 sertifika alıp token üretiyor, hedef servis doğrulayıp politikayı uyguluyordu. "
            "Binlerce mühendisin kodunu değiştirmesi gerektiği için benimsenme yavaştı, "
            "güncellemeler tutarsız yayılıyor ve diller arasında uygulamalar ayrışıyordu. Çözüm "
            "kimliği service mesh’e, yani altyapı varsayılanına taşımak. İlginç bir ayrıntı: "
            "SPIRE Server’ın kayıt cache’ini veritabanından periyodik olarak yeniden kurması "
            "Uber ölçeğinde 30 saniyeden uzun sürüyordu; bir SVID Manager hazırlığı ve olay "
            "tabanlı cache ile kimlik hazır olma süresi 30 saniyeden 600 milisaniyeye indi ve "
            "geçici bir kontrol düzlemi kesintisi artık dağıtılmış geçerli SVID’i olan bir "
            "container’ın başlamasını engellemiyor."
        ),
        "key_points": [
            "Kimlik doğrulamayı uygulama kütüphanesi yerine altyapıya koymak benimsenmeyi hızlandırır.",
            "Kimliğin hazır olma süresi, servis başlangıç süresini doğrudan etkiler.",
            "Kimlik altyapısının kesintisi, çalışan servisleri durdurmamalı.",
        ],
        "for_you": (
            "Servisler arası çağrıda ‘aynı ağdayız, güvenilirdir’ varsayma. Önce mTLS’i (karşılıklı "
            "TLS) bir service mesh ya da sidecar ile varsayılan yap; sonra hangi servisin hangisini "
            "çağırabileceğini bir allowlist ile tanımla."
        ),
        "terms": [
            {"en": "zero trust", "tr": "zero trust", "definition": "Ağ içinde olmayı güven için yeterli saymayıp her bağlantıyı doğrulama yaklaşımı."},
            {"en": "workload identity", "tr": "workload identity", "definition": "Bir servisin ya da işin, kullanıcıdan bağımsız doğrulanabilir kimliği."},
            {"en": "SPIFFE/SPIRE", "tr": "SPIFFE/SPIRE", "definition": "Workload’lara doğrulanabilir kimlik (SVID) veren açık standart ve uygulaması."},
            {"en": "service mesh", "tr": "service mesh", "definition": "Servisler arası iletişimi (şifreleme, yönlendirme, kimlik) altyapı katmanında yöneten yapı."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
