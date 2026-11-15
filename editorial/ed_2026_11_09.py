"""9 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-09"

INTRO = (
    "Bir sistemi durdurabilmek, onu çalıştırabilmek kadar önemli bir özelliktir. OpenAI’ın Control "
    "Room’u, araştırma altyapısındaki model iş yüklerini merkezden izleyip durduran bir ‘kill "
    "switch’ ve en ilginç tasarım kararı, kendisi çökerse de çıktıyı durdurması."
)

DRAFTS = [
    {
        "url": "https://openai.com/index/control-room",
        "slot": "cover",
        "title_tr": "Çökerse de durdursun: OpenAI Control Room ile model iş yüklerini 35 saniyede durdurmak",
        "difficulty": "orta",
        "tags": ["safety", "kill switch", "architecture", "reliability"],
        "summary": (
            "Modeller güçlendikçe güvenlik ve emniyet riskleri büyüyor ve olası sorunları "
            "tespit etmek, gerektiğinde modelleri hızla durdurmak kritik hâle geliyor. OpenAI bunun "
            "için **Control Room**’u kurdu: araştırma altyapısındaki model iş yüklerini izleyen ve "
            "güvenlik sorunu çıkınca hızla durduran merkezî bir sistem. Eğitim ve evaluation için "
            "agentic sampling, veri işleme dahil her araştırma inference iş yükünü bağlıyor, "
            "misalignment monitoring sistemleriyle birlikte çalışıyor ve durdurma ya da "
            "duraklatma kararından sonra model çıktısını **35 saniye içinde** kesiyor. Tasarım "
            "hedefi: diğer sistemler başarısız olsa bile çalışmaya devam etmek ve **Control "
            "Room’un kendisi çökerse de model çıktısını durdurmak.** Harici model serving "
            "yığını doğası gereği zaten daha merkezî ve modelleri hızla kapatacak olgun bir "
            "operasyon yeteneği var; bu yüzden Control Room araştırma altyapısında, ihtiyacın en "
            "büyük olduğu yerde devrede.\n\n"
            "**Nasıl çalışıyor?** Üç parça var: *workload* (çalışan iş: reinforcement learning "
            "deneyi, evaluation, yüksek hacimli sampling ya da veri işleme), *inference engine* "
            "(modelin GPU’larda çalışan hâli; aynı engine birden çok iş yükü tarafından "
            "kullanılabilir) ve merkezî *Control Room servisi*. Servis işleri izliyor ve bir işin "
            "model çıktısı üretmeye devam edip edemeyeceğini kontrol ediyor. Akış şöyle: iş "
            "başlarken workload kodu Control Room’dan yeni bir `job_id` alır; modelden token "
            "örneklemesi gerektiğinde `job_id`’yi inference engine’e gönderir; **engine, isteği "
            "yerine getirmeden önce Control Room’dan izin ister**; Control Room işin sonlandırılıp "
            "sonlandırılmadığına bakar ve sonlandırılmışsa isteği reddeder; engine de workload’a "
            "bir ret cevabı döner, böylece o iş için daha fazla model çıktısı üretilmez. "
            "Her agentic inference yapan araştırma iş yükünün onaylı bir **safety case**’e "
            "bağlı olması zorunlu.\n\n"
            "**Örnek: bir monitoring uyarısına tepki.** Tüm frontier reinforcement learning "
            "işleri bir monitor (eğitilen modelin yaptığı her şeyi inceleyen başka bir model) "
            "ile çalışıyor. Monitoring sistemi bir sorun tespit edip ayrıntıya ve ciddiyete göre "
            "işi durdurmaya karar verirse Control Room’a `job_id`’yi içeren bir durdurma "
            "mesajı gönderir; Control Room işi sonlandırılmış olarak kaydeder ve sonraki "
            "her engine isteği reddedilir."
        ),
        "key_points": [
            "Durdurma yolu çalışma yolunun içinde olmalı: engine her istekte izin sorduğu için durdurma ‘en geç bir sonraki istekte’ etkili olur.",
            "Fail-closed tasarım: Control Room ulaşılamazsa çıktıyı durdur; güvenlik bileşeni çökünce sessizce izin vermek tehlikelidir.",
            "Tek bir `job_id`, birçok sistemi (workload, engine, monitoring) aynı iş etrafında birleştirir.",
            "Her iş yükünü bir onaylı safety case’e bağlamak, ‘kim, neyi, neden çalıştırıyor’ sorusunu baştan cevaplar.",
        ],
        "why_it_matters": (
            "Kill switch’ler çoğu zaman en son yazılan ve test edilen parçadır. Bu yazı, onu "
            "mimarinin merkezine koyuyor: her istek bir izin kontrolünden geçiyor ve izin "
            "sistemi çökünce varsayılan ‘dur’ oluyor."
        ),
        "for_you": (
            "Kendi sistemlerinde aynı kalıbı küçük ölçekte kur. **(1)** Maliyetli ya da riskli "
            "bir arka plan işi (toplu LLM çağrısı, veri silme) için bir `job_id` üret ve iş "
            "her adımda (örneğin her 100 kayıtta bir) bir ‘durduruldu mu?’ bayrağına baksın; "
            "bayrak Redis’te ya da bir tabloda dursun. **(2)** Bayrağa ulaşamazsan işi "
            "**durdur** (fail-closed), devam etme. **(3)** Bu durdurma yolunu bir kez gerçekten "
            "dene ve kaç saniyede etkili olduğunu ölç; yazının ‘35 saniye’ sayısı gibi senin de "
            "bir sayın olsun."
        ),
        "terms": [
            {"en": "kill switch", "tr": "kill switch", "definition": "Bir işi ya da sistemi anında durduran merkezî anahtar."},
            {"en": "fail-closed", "tr": "fail-closed", "definition": "Kontrol bileşeni çökünce işlemi izin vermeden durdurma, yani güvenli tarafa düşme."},
            {"en": "inference engine", "tr": "inference engine", "definition": "Modeli GPU’da çalıştırıp istekleri cevaplayan yazılım katmanı."},
            {"en": "safety case", "tr": "safety case", "definition": "Bir sistemin yeterince güvenli olduğunu kanıtlarla savunan yapılandırılmış belge."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
