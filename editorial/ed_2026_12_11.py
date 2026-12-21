"""11 Aralık 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-12-11"

INTRO = (
    "Model çağırmak bir fonksiyon çağrısı gibi başlar. Netflix’in model serving yazısı, bunun "
    "ne zaman ve neden ayrı bir servise dönüştüğünü ve bedelini anlatıyor. Yanında Cloudflare’in "
    "kendi inference engine’ini neden açık kaynak yaptığı."
)

DRAFTS = [
    {
        "url": "https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1?source=rss----2615bd06b42e---4",
        "slot": "cover",
        "title_tr": "Fonksiyon çağrısından servise: Netflix’te inference’ın klasik ML’den LLM’e evrimi",
        "difficulty": "ileri",
        "tags": ["ML infrastructure", "inference", "architecture", "serving"],
        "summary": (
            "Netflix’te bir model geçmişte bir fonksiyon çağrısı gibiydi: inference adımı, "
            "serving iş akışının geri kalanıyla aynı JVM’de çalışıyordu ve uzun süre bu işi basit "
            "tuttu. Modeller ağırlaştıkça sınırlar çıktı: ihtiyaç duyulan runtime’ların Java "
            "karşılığı yoktu, modeller aynı thread pool ve belleği çekişiyordu ve inference’ı "
            "ölçeklemenin tek yolu tüm serving uygulamasını ölçeklemekti. Platform 2026’da yüzlerce "
            "model türü ve sürümünü destekliyor ve saniyede yaklaşık 1 milyon istek işliyor.\n\n"
            "**Model bir iş akışı.** Netflix’te ‘model’ yalnızca ağırlıklar değil; veriyi "
            "bildirip dönüştüren, feature ve tensor’ları kodlayan, eğitilmiş artifact ile "
            "inference yapan ve çıktıyı skor, sıralı liste ya da LLM çıktısına çeviren, tek bir "
            "versiyonlu artifact olarak yayınlanan bir iş akışı. Böylece aynı mantık hem "
            "offline eğitimde hem online serving’de çalışıyor. İnference adımı üç sözleşmeden "
            "birini kullanıyor: **feature vector → sayısal skor** (lojistik regresyon, gradient "
            "boosted tree), **tensor → tensor** (derin öğrenme) ve **OpenAI API** (LLM’ler). "
            "Sözleşmeler aynı adıma takıldığı için iş akışı yapısı değişmeden doğrusal "
            "regresyonu sinir ağıyla ya da bir LLM çağrısıyla değiştirmek mümkün.\n\n"
            "**Inference’ı süreçten çıkarmak.** İnference ayrı bir servise taşınınca yeni "
            "framework’ler, engine’ler ve donanımlar kullanılabildi: yeni bir framework için "
            "Java kütüphanesi aramak yerine bir engine takılıyor ve modeller CPU tabanlı "
            "serving filosunda olmayan GPU’larda çalışabiliyor. Bu, GPU inference’ı öneri iş "
            "akışlarına getirdi ve sonra ilk iç LLM’leri sundu. Ama bedeli yeni bir sistemdi: "
            "ayrı bir **control plane** (deploy iki sistemden geçiyor ve sıra katı: inference "
            "cluster’ını deploy et, modelin yüklenmesini bekle, sonra serving uygulamasında iş "
            "akışını cluster adresiyle yükle; sabit adres rollback’i zorlaştırıyor), standart "
            "olmayan özel bir API (KServe V2’den farklı proto formatı, her istekte yeniden "
            "serileştirme, özel istemci kütüphanesi) ve iki ayrı inference yolu (aynı JVM’de JNI "
            "ile ya da uzaktan; ikisi birden bakım gerektiriyor).\n\n"
            "**Birleşik inference servisi.** Üç değişiklik: serving iş akışı servisini, inference "
            "servisini ve aralarındaki yönlendirmeyi birlikte deploy eden **tek control plane**; "
            "özel API yerine gRPC üzerinden endüstri standardı **Open Inference Protocol "
            "(KServe V2)**, böylece istemci kütüphanesi ve çoğu engine için yeniden "
            "serileştirme gerekmiyor; ve her model için **tek inference yolu**. (Yazının LLM "
            "serving kısmını ve benchmark sonuçlarını okuyamadım; orijinale bak.)"
        ),
        "key_points": [
            "Adım sözleşmeleri (girdi/çıktı biçimi) sabitse, adımı yerinde çalıştırmaktan ayrı bir servise taşımaya kadar uygulamayı değiştirebilirsin.",
            "Ayrı servise taşımanın bedeli yeni bir control plane, API ve işletme yüküdür.",
            "Standart protokol (KServe V2), özel istemci ve yeniden serileştirme maliyetini kaldırır.",
            "Aynı model mantığını eğitimde ve serving’de çalıştırmak training-serving skew’i azaltır.",
            "Model ve inference’ı birlikte deploy etmek, sıralama ve rollback sorunlarını çözer.",
        ],
        "why_it_matters": (
            "Çoğu ekip modelini önce uygulamasının içinde çalıştırır. Bu yazı, bunun ne zaman "
            "sınıra dayandığını ve ayrılmanın hangi yeni sorunları getirdiğini gösteriyor."
        ),
        "for_you": (
            "Modelini uygulamana gömmüşsen önce arayüzü ayır: `predict(features) -> score` gibi tek "
            "bir sözleşme tanımla ve uygulama bu arayüze bağımlı olsun. Sonra modeli ayrı bir "
            "servise (örneğin ONNX Runtime ya da Triton arkasında) taşımak, çağıran kodu "
            "değiştirmeden yapılabilir. Özel bir protokol yazmak yerine mümkünse standart bir "
            "protokol (gRPC, KServe V2) kullan."
        ),
        "terms": [
            {"en": "model serving", "tr": "model serving", "definition": "Eğitilmiş modeli canlı isteklere cevap verecek biçimde çalıştırma."},
            {"en": "Open Inference Protocol (KServe V2)", "tr": "Open Inference Protocol (KServe V2)", "definition": "Inference sunucularıyla konuşmak için kullanılan açık standart API."},
            {"en": "control plane", "tr": "control plane", "definition": "Kaynakların deploy, yönlendirme ve yaşam döngüsünü yöneten katman."},
            {"en": "tensor", "tr": "tensor", "definition": "Derin öğrenme modellerinin girdi ve çıktı olarak kullandığı çok boyutlu sayı dizisi."},
        ],
    },
    {
        "url": "https://blog.cloudflare.com/open-sourcing-infire/",
        "slot": "brief",
        "title_tr": "Kendi inference engine’ini yazmak: Cloudflare Infire’ı neden referans olarak açık kaynak yaptı",
        "difficulty": "ileri",
        "tags": ["inference", "Rust", "GPU", "open source"],
        "summary": (
            "Cloudflare, GPU kapasitesi talebi arttığında verimliliği artırmak için Rust ile kendi "
            "inference engine’i **Infire**’ı yazmıştı: fikir, GPU başına daha yüksek throughput ile "
            "aynı işi daha az GPU’yla yapmaktı; kendi engine’ini yazmak batching, bellek kullanımı "
            "ve CUDA kernel’leri üzerinde kontrol verdi. Yazıya göre bugün Infire, yeni modeller ve "
            "serving özellikleri konusunda popüler engine’lerin bir nesil gerisinde; ama bir "
            "araştırma projesi olarak amacına ulaştı ve ekip öğrendiklerini paylaşmak için onu "
            "referans bir implementasyon olarak açık kaynak yaptı. İlk birden çok GPU gerektiren "
            "model Llama 4 Scout (Workers AI’da dört H100) oldu ve ağırlıkların ve hesaplamanın "
            "dağıtılmasını gerektirdi. Yazı ayrıca prefill ve decode sunucularının ayrıldığı bir "
            "yapıda KV cache’in RDMA ile aktarımını anlatıyor."
        ),
        "key_points": [
            "Kendi engine’ini yazmanın değeri üretimden çok öğrenme ve kontrol olabilir.",
            "Geride kalan bir projeyi referans olarak açmak, emeği boşa harcamamanın yoludur.",
        ],
        "for_you": (
            "Bir bileşeni kendin yazıp yazmama kararında şunu sor: bakımını sürdürecek misin? "
            "Sürdürmeyeceksen amacı (öğrenmek) bitince belgelendirip arşivle ve hazır bir "
            "kütüphaneye geç."
        ),
        "terms": [
            {"en": "inference engine", "tr": "inference engine", "definition": "Modeli GPU’da çalıştırıp istekleri cevaplayan yazılım katmanı."},
            {"en": "KV cache", "tr": "KV cache", "definition": "Transformer’ın işlediği token’lar için tuttuğu key/value tensörleri."},
            {"en": "RDMA", "tr": "RDMA", "definition": "Bir makinenin belleğinden diğerine işlemciyi yormadan doğrudan veri aktarımı."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
