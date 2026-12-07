"""19 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-19"

INTRO = (
    "Performans regression’ı bulmak, düzeltmek ve düzeldiğini doğrulamak: OpenAI bu döngüyü "
    "agent’lara devreden bir ‘fabrika’ anlatıyor. İlginç kısmı, ilk makul açıklamada duran "
    "agent’a karşı ikinci bir agent’ın itiraz etmesi."
)

DRAFTS = [
    {
        "url": "https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast",
        "slot": "cover",
        "title_tr": "Teşhisi çürütmeye çalışan ikinci agent: OpenAI’ın Performance Factory’si",
        "difficulty": "orta",
        "tags": ["performance", "agent", "debugging", "workflow"],
        "summary": (
            "OpenAI, agentic geliştirmenin hızı karşısında klasik performans mühendisliğinin "
            "yetişemediğini söylüyor ve **Performance Factory**’yi anlatıyor (kendi ürünüyle "
            "kurulu bir iç sistem; sayılar şirketin beyanı). Bir performans alarmı çalınca bir "
            "task açılıyor; bir agent yavaşlamayı araştırıyor, bulgularını task’a yazıyor ve "
            "mühendisin inceleyeceği bir düzeltme öneriyor. Deploy’dan sonra başka bir agent "
            "performansın baseline’a dönüp dönmediğini kontrol ediyor. Üç ayı biraz aşan sürede "
            "1.700’den fazla inceleme izlenmiş, 600’den fazla vakada kök neden bulunmuş.\n\n"
            "Yol aşamalı olmuş: önce elle inceleme (30’dan fazla araç birikmiş), sonra Codex ile "
            "birlikte araştırma, ardından ekibin yöntemini yakalayan ortak bir skill "
            "(`perf-forensics`: yavaşlama ne zaman başladı, hangi istekler etkilendi, deploy ya "
            "da config değişikliği açıklıyor mu), geçmiş regression’lardan kurulu eval’lerle "
            "iyileştirme ve en sonunda uçtan uca iş akışı.\n\n"
            "Dört parça var: yapılandırılabilir iş akışlı bir **task tracker**, hazır işi "
            "agent’lara atayan bir dispatch döngüsü, agent’ı bulutta çalıştıran API ve "
            "abonelikler. Durum ve bulgular tek bir agent’ın context’inde değil task’ta "
            "tutulduğu için iş agent’lar ve mühendisler arasında devredilebiliyor.\n\n"
            "**Adversarial review.** Agent’lar başta ilk makul açıklamada duruyordu. Ayrı bir "
            "oturum teşhisi çürütmeye çalışıyor: suçlanan rollout’a maruz kalmayan benzer "
            "istekler sağlıklı mıydı, değişiklik geri alınınca metrik düzeldi mi? Elle "
            "incelenen 100 kök neden önerisinin yüzde 70’i doğru bulunmuş. Düzeltmeyi "
            "birleştirme kararı mühendiste kalıyor."
        ),
        "key_points": [
            "Alarm eşik aşılınca çalar; regression saatler önce başlamış olabilir.",
            "‘İstekler yavaşladı mı, yoksa zaten yavaş olan istek payı mı arttı’ farklı nedenlere götürür.",
            "İlk makul açıklamayı çürütmeye çalışan ayrı bir adım yanlış teşhisi azaltır.",
            "Durumu agent’ın belleğinde değil görev kaydında tutmak devri mümkün kılar.",
            "Yüzde 70 doğruluk, insan incelemesinin neden hâlâ gerekli olduğunu gösterir.",
        ],
        "why_it_matters": (
            "Buradaki disiplin agent’sız da geçerli: karşı olguyu test etmek, korelasyonu kök "
            "nedenden ayırmanın en pratik yoludur."
        ),
        "for_you": (
            "Bir yavaşlığı incelerken kendi ‘çürütme listeni’ uygula: sorun başlangıcı "
            "deploy zamanıyla gerçekten örtüşüyor mu, etkilenmeyen istek grubu var mı, "
            "rollback metriği düzeltiyor mu? Bulguyu bir issue’ya zaman çizelgesiyle yaz. "
            "Sık yaptığın inceleme adımlarını bir runbook’a döküp sonra otomatikleştir."
        ),
        "terms": [
            {"en": "regression", "tr": "regression", "definition": "Bir değişiklik sonrası daha önce iyi olan davranış ya da performansın kötüleşmesi."},
            {"en": "root cause", "tr": "root cause", "definition": "Belirtinin arkasındaki asıl neden."},
            {"en": "counterfactual", "tr": "counterfactual", "definition": "‘Bu değişiklik olmasaydı ne olurdu?’ sorusunun cevabı."},
            {"en": "flame graph", "tr": "flame graph", "definition": "Zamanın hangi çağrı yığınlarında harcandığını gösteren grafik."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
