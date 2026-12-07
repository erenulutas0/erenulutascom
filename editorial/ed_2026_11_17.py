"""17 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-17"

INTRO = (
    "‘İsteği LLM’e ver, gerisini o halletsin’ en kolay tasarım. Netflix, TV ekranındaki yeni "
    "keşif deneyimi için bunun tersini seçti: LLM yolu önerebilir, ama çalışıp çalışmayacağına "
    "kod karar verir."
)

DRAFTS = [
    {
        "url": "https://netflixtechblog.com/engineering-ai-discover-e244944cdc38?source=rss----2615bd06b42e---4",
        "slot": "cover",
        "title_tr": "LLM önersin, kod karar versin: Netflix AI Discover’ın plan-and-execute mimarisi",
        "difficulty": "ileri",
        "tags": ["agent", "recommender systems", "architecture", "LLM"],
        "summary": (
            "Netflix, TV uygulamasında küçük bir kullanıcı grubu için **AI Discover** sekmesini "
            "açtı: kullanıcı ‘Quick Watches’ gibi bir tema seçiyor, eşleşen yapımları, neden "
            "uyduklarına dair kısa bir notu ve daha dar temaları görüyor. Arkasındaki yeni "
            "**intelligence layer** bir agent harness: her istekte LLM’lerin öneri sistemleriyle "
            "nasıl birleşeceğine karar veriyor.\n\n"
            "İsteğin tamamını LLM’e vermek en basit yol olurdu, ama her tur birinin salonundaki "
            "ekranda bitiyor ve bu ölçekte nadir hatalar bile günde çok kez yaşanıyor. Kısıtlar "
            "net: her öneri katalogdaki gerçek ve erişilebilir bir yapım olmalı; LLM çağrıları "
            "en yavaş ve pahalı kısım; kullanıcı LLM hata verse bile her zaman bir sayfa görmeli.\n\n"
            "Katman iki parça: neyin çalışacağına karar veren **controller** ve çalıştıran "
            "**executor**. Bir plan, onaylı adımlardan oluşan bir graf; her adım bir "
            "**capability** (retrieval, ranking, generation, packaging) çalıştırıyor. Capability "
            "girdilerini, çıktılarını, görebileceği context’i ve hata durumunda ne olacağını "
            "beyan ediyor; böylece plan çalışmadan önce doğrulanabiliyor.\n\n"
            "Alışılmış agent döngüsü (düşün, tool çağır, sonucu oku, tekrar düşün) esnek ama kaç "
            "adım süreceğini baştan bilemezsin. Netflix **plan-and-execute** kullanıyor: planlar "
            "ya test edilmiş hazır planlardan ya da LLM’in o an yazdığı taslaktan geliyor; "
            "hangisinin sunulacağını Netflix’in router’ı belirliyor ve ikisi de aynı kontrollerden "
            "geçiyor. Planner yavaşsa ya da planı kontrolü geçemezse test edilmiş plana düşülüyor.\n\n"
            "Sistem model bağımsız: tüm LLM’ler ortak bir arayüzün arkasında ve bir model "
            "değiştirilmeden önce aynı görevlerde otomatik kontroller ve LLM judge’larla "
            "puanlanıyor. Davranışın büyük kısmı sunucudaki prompt ve konfigürasyonda olduğu için "
            "TV uygulaması güncellemesi beklenmiyor."
        ),
        "key_points": [
            "Olasılıksal bir bileşenin çıktısını güvenilmeyen girdi gibi doğrula.",
            "Planı önce üret, doğrula, sonra çalıştır: adım sayısı ve maliyet baştan bilinir.",
            "Her zaman test edilmiş bir fallback planın olsun.",
            "Capability’ler girdi, çıktı ve hata davranışını beyan ederse plan statik olarak kontrol edilebilir.",
            "Model değiştirmek ölçülen bir karar olmalı: aynı görevler, aynı kontroller.",
        ],
        "why_it_matters": (
            "Bu yazı, kullanıcıya dönük bir LLM özelliğinde esneklik ile güvenilirlik arasında "
            "nasıl çizgi çekileceğini somut bir mimariyle gösteriyor."
        ),
        "for_you": (
            "Bir LLM akışında modelden serbest eylem yerine JSON bir **plan** iste: "
            "`[{\"step\": \"search\", \"args\": ...}]`. Planı çalıştırmadan önce kodla doğrula: "
            "adım izinli mi, argümanlar şemaya uyuyor mu, adım sayısı sınırın altında mı? "
            "Geçemezse sabit bir varsayılan akışı çalıştır. Bu, serbest döngüye göre hem ucuz hem "
            "test edilebilirdir."
        ),
        "terms": [
            {"en": "agent harness", "tr": "agent harness", "definition": "LLM’i ne zaman çağıracağını ve çıktısıyla ne yapılacağını yöneten kod katmanı."},
            {"en": "plan-and-execute", "tr": "plan-and-execute", "definition": "Agent’ın önce tüm planı üretip doğruladığı, sonra çalıştırdığı desen."},
            {"en": "grounding", "tr": "grounding", "definition": "Model çıktısını gerçek ve doğrulanabilir verilere bağlama."},
            {"en": "tail latency", "tr": "tail latency", "definition": "İsteklerin en yavaş küçük diliminde görülen gecikme."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
