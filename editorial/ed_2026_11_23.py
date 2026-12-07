"""23 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-23"

INTRO = (
    "Bir yılda 1’den 5.000’i aşan agent skill. Uber’in yazısı, skill’leri yazmaktan sonraki "
    "kısmı anlatıyor: dağıtım, ölçüm, maliyet. Yanında Cloudflare’in DNS’i production’da "
    "sürekli deneyen test sistemi."
)

DRAFTS = [
    {
        "url": "https://www.uber.com/blog/optimizing-ubers-agent-skills/",
        "slot": "cover",
        "title_tr": "5.000 skill nasıl yönetilir? Uber’de ayda 1 milyon çağrının eval’i",
        "difficulty": "orta",
        "tags": ["agent", "evaluation", "cost", "developer experience"],
        "summary": (
            "Skill, bir agent’a tek bir işi iyi yapmayı öğreten Markdown dosyası: PR açmak, "
            "metrik sorgulamak gibi. Uber’in paylaşılan skill pazarı Ekim 2025’teki tek skill’den "
            "bir yılda 5.000’i geçti; bir ayda 1 milyondan fazla çağrı oldu. Yükleme üç aşamalı "
            "olduğu için binlerce skill pahalı değil: ad ve açıklama (yaklaşık 100 token) hep "
            "yüklü, gövde skill çalışınca, script ve referanslar yalnızca gerekince.\n\n"
            "Skill’ler bir Git reposunda; sahip, review ve geçmiş hazır geliyor. Üç katman var: "
            "her ekibin açabildiği **domain**, yaygın kullanılıp bakımı yapılan **core** ve "
            "herkeste açık yaklaşık 100 **always-on** skill. `aifx` adlı bir CLI farklı "
            "agent’lara (Claude Code, Codex, OpenCode) aynı skill’leri kuruyor. Kullanım "
            "OpenTelemetry hook’larıyla ölçülüyor; prompt metni ve dosya içeriği taşınmıyor.\n\n"
            "**Ablation.** Aynı gerçek prompt’lar skill’li ve skill’siz çalıştırılıp kör bir "
            "judge’a daha iyi cevap seçtiriliyor. Çoğu durumda skill oturumu daha başarılı ve "
            "ucuz yapmış. Veri ambarı sorgusu skill’i örneğinde skill’siz oturumlar yüzde 13 "
            "daha çok tool çağrısı yapmış, tool hatası altı kat artmış, yüzde 31 uzun sürmüş; "
            "skill’li cevap karşılaştırmaların yüzde 87’sini kazanmış. Model güçlendikçe fazla "
            "kelime zarar verebildiği için kelime çıkarmak da test ediliyor.\n\n"
            "**Maliyet kaldıraçları:** hiç değişmeyen adımları LLM yerine script’e taşımak; "
            "skill’i ucuz modelli bir subagent’ta çalıştırıp ana oturuma yalnızca sınırlı özet "
            "döndürmek (bir tracing skill’inde çağrı maliyeti yüzde 46 düşmüş); küçük ve her "
            "zaman gereken sonucu yükleme anında üretip bir model turunu kaldırmak."
        ),
        "key_points": [
            "Skill’in açıklaması her zaman bağlamda; kısa ve ne zaman kullanılacağını söyleyen olmalı.",
            "Skill’li ve skill’siz karşılaştırma, faydayı hissiyattan ölçüme taşır.",
            "Bağlama giren her şeyin bedeli sonraki her turda yeniden ödenir.",
            "Değişmeyen adımı koda taşı; model yalnızca karar gereken yerde çalışsın.",
            "Skill’lere de sahip, review ve KPI olan yazılım gibi davran.",
        ],
        "why_it_matters": (
            "Agent talimatları hızla bir kod tabanına dönüşüyor. Ölçülmezse büyüyor, pahalılaşıyor "
            "ve kimse hangisinin işe yaradığını bilmiyor."
        ),
        "for_you": (
            "Kendi agent talimat dosyalarını repoda tut. En çok kullandığın birini al, 10 gerçek "
            "görevi onunla ve onsuz çalıştırıp süre, tool hatası ve sonuç kalitesini karşılaştır. "
            "Her seferinde aynı olan komut dizisini script yapıp dosyada yalnızca ‘şunu çalıştır’ de."
        ),
        "terms": [
            {"en": "skill", "tr": "skill", "definition": "Agent’a belirli bir işi nasıl yapacağını öğreten talimat paketi."},
            {"en": "ablation", "tr": "ablation", "definition": "Bir parçayı çıkarıp sonucun nasıl değiştiğini ölçme."},
            {"en": "subagent", "tr": "subagent", "definition": "Ana agent’ın bir alt işi kendi bağlamında yapması için başlattığı agent."},
        ],
    },
    {
        "url": "https://blog.cloudflare.com/probing-dns-at-cloudflare/",
        "slot": "brief",
        "title_tr": "Testler geçti, dashboard yeşil, production bozuk: Cloudflare DNS’i nasıl probe ediyor",
        "difficulty": "orta",
        "tags": ["testing", "DNS", "synthetic monitoring", "release"],
        "summary": (
            "Cloudflare DNS ekibi, kayıtları edge’e yayımlayan servisin bir rollout’unda bazı "
            "değişikliklerin saatlerce yayımlanmadan beklediğini yaşadı: servis sağlıklıydı ama "
            "yeni hostname’ler geç çözülüyor, sertifika verilemiyordu. DNS hataları yavaş, "
            "dağınık ve kısmi olduğu için yakalanması zor. Çözüm, günde yüz milyonlarca test "
            "çalıştıran uçtan uca test aracı **Flamingo**’ya DNS desteği eklemek: her veri "
            "merkezinden, sürekli ve production’a karşı. Rust ile yazılan modüler yapı sayesinde "
            "yeni protokol yalnızca eylem mantığı yazılarak ekleniyor; zamanlama ve kaynak "
            "yönetimi üst katmanda. Propagation ölçümleri artık bir release’in ilerleyip geri "
            "alınacağına karar veriyor."
        ),
        "key_points": [
            "Sağlık kontrolü ‘süreç ayakta’ der; kullanıcının gördüğü sonucu ölçmez.",
            "Production’a karşı sürekli synthetic test, release kapısı olabilir.",
        ],
        "for_you": (
            "Her kritik akış için küçük bir synthetic test yaz: kayıt oluştur, sonucun "
            "görünmesini bekle, süreyi ölç. Bunu deploy sonrası otomatik çalıştır ve süre eşiği "
            "aşılırsa rollback tetikle."
        ),
        "terms": [
            {"en": "synthetic monitoring", "tr": "synthetic monitoring", "definition": "Gerçek kullanıcı yerine otomatik isteklerle sistemi sürekli sınama."},
            {"en": "propagation", "tr": "propagation", "definition": "Bir değişikliğin tüm sunuculara yayılması."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
