"""7 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-07"

INTRO = (
    "‘Reklamı görenler daha çok satın aldı’ bir kanıt değildir. Netflix, doğru karşılaştırma "
    "grubunu bulmak için reklamı son anda göstermeyen ‘ghost ads’ yöntemini anlatıyor. "
    "Yanında Meta’dan agent’larla kapasite optimizasyonu."
)

DRAFTS = [
    {
        "url": "https://netflixtechblog.com/to-catch-an-uplift-measuring-the-impact-of-ads-on-netflix-b5f3e838b56d?source=rss----2615bd06b42e---4",
        "slot": "cover",
        "title_tr": "Gösterilmeyen reklamı loglamak: Netflix’te ghost ads ile uplift ölçümü",
        "difficulty": "orta",
        "tags": ["experimentation", "A/B testing", "causal inference", "ads"],
        "summary": (
            "Reklamveren erişim değil, reklamın **artımlı** etkisini bilmek istiyor. İzleyiciyi "
            "treatment ve control diye bölmek yetmiyor: sınırlı reklam alanı ve rekabet yüzünden "
            "treatment grubunun çoğu reklamı hiç görmüyor; ölçtüğün şey görme etkisi değil, "
            "uygun olma etkisi. Treatment’ın yüzde 20’si gördüyse sonuç 5 kat küçük çıkar. "
            "Yalnızca görenleri tüm control ile karşılaştırmak ise grupları bozar (şapka reklamı "
            "şapka takanlara hedeflenir).\n\n"
            "Doğru karşılaştırma: reklamı görenler ile **deney olmasaydı görecek olan** control "
            "üyeleri. Netflix bunun için ghost ads’i canlı açık artırmaya gömmüş. Control "
            "üyesinin isteği normal hedefleme, ranking ve teklif adımlarından geçiyor; "
            "incelenen reklam kazanırsa son adımda gizleniyor, ikinci en iyi teklif sunuluyor ve "
            "bir **ghost impression** loglanıyor. Simüle edilmiş açık artırma kullanmadıkları "
            "için karşı durum modele bağlı değil; bedeli daha ağır mühendislik ve canlı "
            "teslimata dokunduğu için dikkatli izleme.\n\n"
            "Üç aşama: atama, üye geldikçe kampanya ve üye kimliğinin MurmurHash3 ile hash’lenmesi "
            "(atama zaman içinde tutarlı); uygulama, tek noktada, teklifler değerlendirildikten "
            "sonra; loglama, gerçek gösterimin loglandığı ana benzer biçimde. Her deneyde "
            "ghost mekanizmasının çalıştığını ve iki grubun benzer olduğunu doğrulayan "
            "metrikler izleniyor; ayrıca kısa kayan pencerede örneklem oran uyumsuzluğuna (SRM) "
            "bakılarak açık artırmadaki üst değişiklikler yakalanıyor. Aynı altyapı Brand Lift "
            "(anket) ve Conversion Lift ölçümlerini besliyor."
        ),
        "key_points": [
            "Eligibility etkisi ile exposure etkisi farklı sayılardır.",
            "Gruplardan birine sonradan filtre uygulamak randomizasyonu bozar.",
            "Control tarafında ‘gösterilecekti’ anını loglamak karşılaştırılabilir grup verir.",
            "Deterministik hash ile atama, tablo tutmadan tutarlılık sağlar.",
            "Deney altyapısının doğru çalıştığını ayrı metriklerle sürekli denetle.",
        ],
        "why_it_matters": (
            "Aynı tuzak her özellik ölçümünde var: özelliği kullananlar zaten farklı insanlardır. "
            "Nedensellik için ‘olmasaydı’ grubunu doğru kurmak gerekir."
        ),
        "for_you": (
            "A/B testinde ataması `hash(experiment_id + user_id)` ile yap. Özelliğin "
            "tetikleneceği anı **iki grupta da** logla (control’de özellik gösterilmese bile) ve "
            "analizi bu tetiklenen kullanıcılar üzerinden yap. Grup büyüklükleri beklenen orandan "
            "sapıyorsa sonuca bakmadan önce hatayı ara."
        ),
        "terms": [
            {"en": "incrementality", "tr": "incrementality", "definition": "Bir müdahalenin, olmasaydı gerçekleşmeyecek ek etkisi."},
            {"en": "ghost ads", "tr": "ghost ads", "definition": "Control grubunda reklamı göstermeyip ‘gösterilecekti’ anını loglama yöntemi."},
            {"en": "sample ratio mismatch (SRM)", "tr": "sample ratio mismatch (SRM)", "definition": "Deney gruplarının büyüklük oranının planlanandan sapması."},
            {"en": "counterfactual", "tr": "counterfactual", "definition": "Müdahale olmasaydı gerçekleşecek durum."},
        ],
    },
    {
        "url": "https://engineering.fb.com/2026/12/07/ml-applications/from-domain-expertise-to-ai-agents-scaling-ads-inference-fleet-optimization-at-meta/",
        "slot": "brief",
        "title_tr": "Agent verimliliği hızlı buluyor, güvenli olduğunu kanıtlamak yavaş: Meta ASEA",
        "difficulty": "ileri",
        "tags": ["agent", "capacity", "ML infrastructure", "autoscaling"],
        "summary": (
            "Büyük inference filolarında doğru yapılandırma model ve donanıma göre değişiyor, "
            "zamanla da kayıyor; temkinli varsayılanlar kapasiteyi sessizce boşta bırakıyor. "
            "Meta’nın **Ads Serving Efficiency Agent**’ı (ASEA), mühendislerin karar kurallarını "
            "ve güvenlik sınırlarını taşıyan uzman subagent’ları yöneterek autoscaling, load "
            "balancing, kullanılmayan deployment’lar ve container boyutu için öneri çıkarıyor. "
            "İlk dört ayda reklam inference servisinin kapasite verimliliği hedefinin yaklaşık "
            "üçte ikisine katkı verdi. Her öneriyi mühendis inceliyor; onaylanan değişiklik "
            "izlenen canary’den geçiyor. Ana ders: agent’lar fırsatı, güvenli olduğunu "
            "kanıtlayabildiklerinden hızlı buluyor; darboğaz artık doğrulama."
        ),
        "key_points": [
            "Darboğaz keşiften doğrulamaya kayıyor.",
            "Yanlış metriğe bağlı autoscaling gerçek darboğazı görmez.",
            "Öneri otomatik, onay ve rollout insan denetiminde.",
        ],
        "for_you": (
            "Autoscaling eşiğini varsayımla değil yük testiyle belirle: hangi kaynak önce "
            "doyuyor (CPU, bellek, bağlantı)? Ölçekleme metriğin o kaynak olsun."
        ),
        "terms": [
            {"en": "canary", "tr": "canary", "definition": "Değişikliği önce küçük bir dilimde deneyip izleme."},
            {"en": "headroom", "tr": "headroom", "definition": "Ani yük için bırakılan yedek kapasite payı."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
