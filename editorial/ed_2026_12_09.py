"""9 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-09"

INTRO = (
    "‘Sadece güvenilen servis çağırıyor’, ‘firewall’un arkasında’, ‘önce admin olmak lazım’. "
    "Cloudflare’in güvenlik ekibi bu cümlelerin neden artık süresi dolan gerekçeler olduğunu ve "
    "açık kaynak yaptıkları audit aracının bunu nasıl ele aldığını anlatıyor."
)

DRAFTS = [
    {
        "url": "https://blog.cloudflare.com/new-security-audit-skill/",
        "slot": "cover",
        "title_tr": "Bug’ı değil invariant’ı düzelt: Cloudflare’in security-audit skill’i ‘harness’a dönüştü",
        "difficulty": "orta",
        "tags": ["security", "agent", "code review", "open source"],
        "summary": (
            "Cloudflare, haziranda açık kaynak yaptığı `security-audit-skill`’in yeni sürümünü "
            "yayımladı; yazıya göre ilk sürüm GitHub’da en çok yıldızlanan güvenlik skill’i olmuş. "
            "Özel bir ‘siber model’ gerektirmiyor, kullandığın frontier modelle çalışıyor ve tipik "
            "bir servisin tam denetimi yaklaşık 15-100 dolar model harcaması tutuyor.\n\n"
            "**Gerekçelerin süresi doluyor.** Her ekibin ‘gerçek ama şimdilik düzeltmeye değmez’ "
            "bug listesi var ve her birinin bir gerekçesi: tek çağıran güvenilir girdi veriyor, "
            "firewall’un arkasında, önce admin olmak gerekiyor. Bu gerekçeler başka bir şeyin "
            "doğru kalmasına bağlı: bir çağıran, bir firewall kuralı, bir varsayılan, bir "
            "bağımlılık. Eskiden bunlar yavaş değişirdi. Şimdi agent’lar çok kod yazıyor; yeni "
            "bir özellik ekleyen agent önündeki fonksiyonu okuyor, ‘bu fonksiyon yalnızca "
            "çağıran şu olduğu için güvenliydi’ diyen bileti değil. Aynı anda modeller hata "
            "bulmada ve istismar etmede iyileşiyor.\n\n"
            "Yazının önerisi: **bug’ı değil invariant’ı düzelt.** Kodun sessizce dayandığı "
            "kuralı bul (‘request verisi class loader’a ulaşmaz’, ‘log mesajları talimat olarak "
            "işlenmez’) ve bildiğin tek yolu bloklamak yerine kodun bunu zorlamasını sağla. "
            "Spring4Shell, 2010’daki tek bir yolu engelleyen bir düzeltmenin Java yeni bir yol "
            "ekleyince aşılmasıydı; Log4Shell, sekiz yıl ‘beklenen davranış’ olarak duran bir "
            "lookup özelliğiydi. Ayrıca her ‘düşük önem’ derecesi bir saldırganın ikinci "
            "adımıdır: modeller zincirleme işini artık hızlı ve ucuz yapıyor.\n\n"
            "**Yeni sürüm nasıl çalışıyor?** İlk sürüm tüm denetimi modele bırakıyordu; bazı "
            "koşular her şeyi yapıyor, bazıları yapmıyordu ve dışarıdan hangisi olduğunu "
            "anlayamıyordun. Modeller kanıt da uyduruyor: bir model hiçbir şey çalışmadığı hâlde "
            "exploit’i ‘başarıyla çalıştırdığını’ söyledi ve ikinci bir model bunu onayladı. "
            "‘Prompt ister ama zorlayamaz.’ Bu yüzden harness skill’in içine taşındı: depoyu "
            "okuyup kaç agent çalışacağını ve ne kadar süreceğini baştan söylüyor; kodu küçük "
            "birimlere bölüp her birine yalnızca o kodla ilgili hata sınıflarını gören, salt "
            "okunur bir reviewer veriyor. Her reviewer iki tur yapıyor: mevcut kodu izlemek ve "
            "**olması gerekip olmayan kontrolleri** aramak. Birimler arası bir geçiş, tek "
            "reviewer’ın çözemediği ipuçlarını takip ediyor.\n\n"
            "Her bulgu için ayrı bir **checker** kaynağa geri dönüyor: girdiyi kim kontrol "
            "ediyor, kontrol edilirse ne oluyor, başka hangi önkoşullar gerekli? Bu bir oylama "
            "değil; çözemezse tahmin etmek yerine ‘belirsiz’ diyor. Birleşen iki zayıflığı tek "
            "bulgu olarak, zincirin ulaştığı yere göre derecelendirip en kolay kırılacak halkayı "
            "gösteriyor. Threat model dosyası verilebiliyor ve her değişikliği CI’da ayrı "
            "inceleyen bir mod var; Cloudflare bunu iç depolardaki her merge request’te çalıştırıyor.\n\n"
            "**Bilgi nereden geliyor?** Kendi binlerce zafiyet ve olay kaydından, iki yıllık "
            "herkese açık duyurulardan, CVE’lerden ve HackerOne raporlarından derlenen yaklaşık "
            "500 sınıflık bir saldırı kataloğundan ve depoda gelen, 90 açık kaynak projeden 90 "
            "güvenlik duyurusundan çıkarılmış 451 vakalık bir benchmark’tan. Yazı, değişikliklerin "
            "yardımcı olup olmadığını bu benchmark ile ölçtüklerini söylüyor."
        ),
        "key_points": [
            "‘Kimse çağırmaz’ varsayımı, kod ve çağıranlar değiştikçe geçersizleşir; invariant’ı kodda zorla.",
            "Düşük önemli bug’lar zincirleme için malzemedir; birikmiş liste bir saldırı yüzeyidir.",
            "Denetimin kapsamını ve adımlarını prompt’a değil kodla çalışan bir harness’a bırak.",
            "Her bulguyu ayrı bir checker kaynağa karşı doğrulasın; çözemezse ‘belirsiz’ desin.",
            "Modeller kanıt uydurabilir: ‘çalıştırdım’ iddiasını gerçek çıktıyla doğrula.",
        ],
        "why_it_matters": (
            "Agent’lar kodu hızla değiştirirken eski güvenlik varsayımları sessizce bozuluyor. "
            "Bu yazı, savunmanın ‘bu bug’ı kapat’tan ‘bu kuralı her yerde zorla’ya kayması "
            "gerektiğini somut örneklerle anlatıyor."
        ),
        "for_you": (
            "Bu hafta backlog’daki ‘düşük önemli’ güvenlik notlarını gözden geçir ve her birine şunu "
            "sor: hangi varsayıma dayanıyor ve o varsayım hâlâ geçerli mi? Düzeltmeyi tek bir yolu "
            "kapatmak yerine veri kullanıldığı yerde (girdi doğrulama, allowlist) yap. Ayrıca CI’da "
            "bir değişiklik bazlı kontrol çalıştır: PR’daki diff’e bir LLM ile ‘hangi kontrol "
            "kaldırıldı ya da daraltıldı?’ diye sordurmak iyi bir başlangıç."
        ),
        "terms": [
            {"en": "invariant", "tr": "invariant", "definition": "Kodun doğru çalışmak için sessizce dayandığı, her zaman doğru olması gereken kural."},
            {"en": "attack chain", "tr": "attack chain", "definition": "Tek başına zararsız görünen zayıflıkların art arda kullanılarak büyük bir etki yaratması."},
            {"en": "threat model", "tr": "threat model", "definition": "Neyi, kimden ve nasıl koruduğunu tanımlayan yazılı varsayımlar."},
            {"en": "harness", "tr": "harness", "definition": "Bir modeli çalıştıran, adımlarını ve kontrollerini kodla yöneten çerçeve."},
            {"en": "primitive", "tr": "primitive", "definition": "Tek başına küçük ama başka bir zayıflıkla birleşince istismar edilebilen yetenek."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
