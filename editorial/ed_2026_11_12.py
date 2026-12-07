"""12 Kasım 2026 sayısı."""

from pipeline.compose import save_edition

DATE = "2026-11-12"

INTRO = (
    "Agent büyütülmüş bir chatbot değil. AWS’nin referans mimarisi, bir hedefe doğru döngü "
    "hâlinde çalışan bir sistemin her adımında policy, trace ve onay noktasının nereye "
    "konacağını katman katman çiziyor."
)

DRAFTS = [
    {
        "url": "https://aws.amazon.com/blogs/architecture/inside-an-enterprise-ai-agent-a-governed-observable-loop-architecture/",
        "slot": "cover",
        "title_tr": "Chatbot değil, döngü: governed ve observable bir enterprise agent mimarisi",
        "difficulty": "orta",
        "tags": ["agent", "architecture", "governance", "observability"],
        "summary": (
            "Bir chatbot her mesaja tek tek cevap verir. Agent ise bir hedefe doğru çalışmaya devam "
            "eder: isteği okur, işi adımlara böler, gerekli bilgiyi çeker, kanıtı tartar, dış "
            "tool’ları çağırır ve devam mı edeceğine yoksa cevap mı döneceğine karar vermeden önce "
            "sonucu kontrol eder. Her adım gerçek sistemlere ve veriye dokunduğu için governance, "
            "observability ve güven kontrolleri **her adımda** bulunmalı.\n\n"
            "AWS’nin referans mimarisi beş katmandan oluşuyor: kimlik ve policy’yi uygulayan bir "
            "**API gateway**; beş fazlı bir **agent runtime** (Understand, Plan, Retrieve, Reason, "
            "Act and Observe); agent’a hafıza veren **knowledge and state** katmanı; model ve "
            "tool’lar için **platform services**; ve hepsini kesen bir **trust and control** "
            "çerçevesi. Dört hedef açık: her eylem bir policy kapısından, onay akışından ya da "
            "guardrail’den geçmeli; her adım latency, token, tool durumu ve yürütme yolunu içeren "
            "bir trace üretmeli; agent ile kullanıcı arasında confidence scoring, eval ve insan "
            "kontrol noktaları olmalı; döngü tool sonuçlarıyla her turda anlayışını keskinleştirmeli.\n\n"
            "En riskli faz **Act and Observe**, çünkü gerçek sistemleri değiştiriyor. Her tool "
            "çağrısı tam istek ve cevabıyla loglanıyor; yazma, silme ve gönderme gibi yıkıcı "
            "eylemler çalışmadan önce risk düzeyine göre otomatik kontrol, insan onayı ya da "
            "ikisinden geçiyor. Runtime ile platform arasında duran **tool gateway** tek kontrol "
            "noktası: RBAC, girdi doğrulama, policy, rate limit ve maliyet bütçesi orada. "
            "**Model gateway** ise birçok modelin önünde tek arayüz sunuyor: görevi uygun modele "
            "yönlendiriyor, biri hata verince diğerine düşüyor ve model değişince agent kodu "
            "değişmiyor. Hafıza dört katman: kurumsal arama, vector index, kısa süreli session "
            "belleği ve oturumlar arası uzun süreli bellek.\n\n"
            "Yazının vurguladığı bir nokta da maliyet: birçok kurumda token harcaması, getirdiği "
            "verimlilikten hızlı büyüyor; agent inference’ı değer kattığı yerde harcayacak "
            "biçimde tasarlanmalı."
        ),
        "key_points": [
            "Agent’ın farkı döngüdür; döngünün her adımı ayrı bir kontrol ve kayıt noktasıdır.",
            "Tüm tool çağrılarını tek bir gateway’den geçirmek, yetki, rate limit ve bütçeyi tek yerde zorlar.",
            "Yıkıcı eylemler (yazma, silme, gönderme) onay kapısının arkasında olmalı.",
            "Model gateway, model değişimini kod değişikliği olmaktan çıkarır.",
            "Maliyet kontrolü sonradan eklenen bir rapor değil, mimarinin parçası olmalı.",
        ],
        "why_it_matters": (
            "Agent demoları genelde döngüyü gösterir, döngünün etrafındaki kontrolleri değil. "
            "Bu mimari, production’a geçerken eksik kalan parçaların bir kontrol listesi."
        ),
        "for_you": (
            "Küçük bir agent’ta bile üç parçayı baştan kur: tüm tool çağrılarının geçtiği tek bir "
            "`call_tool()` fonksiyonu (yetki kontrolü, süre ve token logu, bütçe sayacı); yazan ya "
            "da silen tool’lar için `requires_approval=True` işareti; ve döngü için bir üst sınır "
            "(`max_steps`, `max_cost`). Sınır yoksa takılan bir agent faturayı sessizce büyütür."
        ),
        "terms": [
            {"en": "agent runtime", "tr": "agent runtime", "definition": "Agent’ın anlama, planlama, eylem döngüsünü yürüten çalışma katmanı."},
            {"en": "tool gateway", "tr": "tool gateway", "definition": "Her tool çağrısının yetki, policy ve limit kontrolünden geçtiği tek nokta."},
            {"en": "RBAC", "tr": "RBAC", "definition": "Role-based access control: yetkileri kullanıcılara rolleri üzerinden verme."},
            {"en": "approval gate", "tr": "approval gate", "definition": "Riskli bir eylemin çalışmadan önce otomatik ya da insan onayından geçtiği kapı."},
        ],
    },
]

if __name__ == "__main__":
    save_edition(DATE, INTRO, DRAFTS)
