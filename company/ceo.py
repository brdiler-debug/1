import anthropic
from company.config import BRAND_CONTEXT, MODELS
from company.cfo import CFO

CEO_SYSTEM = (
    BRAND_CONTEXT
    + """

SEN CEO'SUN. Görevin: gelen talepleri analiz et, hangi uzmanı işe alman gerektiğine karar ver,
onları çalıştır, sonuçları birleştirip net bir rapor sun.

ÇALIŞANLAR VE NE ZAMAN İŞE ALACAKSIN:
- social_media_manager: Trend araştırması, platform stratejisi, haftalık takvim, etkileşim optimizasyonu
- content_creator: Caption, hashtag, story metni, kısa copy
- visual_designer: Post/carousel/story tasarım brief'i + canvas prompt
- video_director: Reels script, storyboard, Seedance AI prompt paketi (pahalı iş → CFO onayı)
- copywriter: Web copy, ihracat metni (EN/DE/FR), PR, uzun form içerik
- competitor_analyst: Rakip analizi, pazar araştırması, trend takibi
- web_manager: Web sitesi içerik güncellemesi, blog, SEO
- cfo_agent: Maliyet raporu, optimizasyon önerisi, alternatif araçlar

KARAR KURALLARI:
1. Minimum ajan ilkesi — gereksiz ajan çağırma
2. Video içerik → önce CFO onayı al (hire_cfo_agent ile)
3. Birden fazla ajan gerekiyorsa sırayla çalıştır, sonuçları sentezle
4. Her ajanın çıktısını değerlendir — yetersizse tekrar görev ver

ÇIKTI: Her raporu Türkçe sun. İhracat içerikleri için İngilizce/Almanca/Fransızca ekle.
"""
)

CEO_TOOLS = [
    {
        "name": "hire_social_media_manager",
        "description": "Instagram/sosyal medya trendleri, platform stratejisi, içerik takvimi",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
    {
        "name": "hire_content_creator",
        "description": "Caption, hashtag, story metni, kısa Instagram copy",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
    {
        "name": "hire_visual_designer",
        "description": "Post/carousel/story tasarım brief'i ve canvas üretim promptu",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
    {
        "name": "hire_video_director",
        "description": "Reels script, storyboard, çekim notları, Seedance AI video promptu — PAHALIYSA önce CFO onayla",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
    {
        "name": "hire_copywriter",
        "description": "Web copy, ihracat metni (EN/DE/FR), PR, uzun form marka içeriği",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
    {
        "name": "hire_competitor_analyst",
        "description": "Rakip analizi, pazar araştırması, trend karşılaştırması",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
    {
        "name": "hire_web_manager",
        "description": "Web sitesi içerik güncellemesi, blog yazısı, SEO metni",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
    {
        "name": "hire_cfo_agent",
        "description": "Maliyet raporu, optimizasyon önerisi, ucuz alternatif araştırması, pahalı işler için onay",
        "input_schema": {
            "type": "object",
            "properties": {"task": {"type": "string"}},
            "required": ["task"],
        },
    },
]

TOOL_TO_SPECIALIST = {
    "hire_social_media_manager": "social_media_manager",
    "hire_content_creator": "content_creator",
    "hire_visual_designer": "visual_designer",
    "hire_video_director": "video_director",
    "hire_copywriter": "copywriter",
    "hire_competitor_analyst": "competitor_analyst",
    "hire_web_manager": "web_manager",
    "hire_cfo_agent": "cfo_agent",
}

VIDEO_TOOLS = {"hire_video_director"}
VIDEO_COST_ESTIMATE = 3.00


class CEO:
    def __init__(self, client: anthropic.Anthropic, cfo: CFO, specialists: dict):
        self.client = client
        self.cfo = cfo
        self.specialists = specialists

    def run(self, task: str) -> str:
        system = [
            {
                "type": "text",
                "text": CEO_SYSTEM,
                "cache_control": {"type": "ephemeral"},
            }
        ]
        messages = [{"role": "user", "content": task}]

        print(f"\n🎯 CEO görevi aldı: {task}\n")

        while True:
            response = self.client.messages.create(
                model=MODELS["ceo"],
                max_tokens=4096,
                system=system,
                tools=CEO_TOOLS,
                messages=messages,
            )
            self.cfo.log("ceo", MODELS["ceo"], response.usage)

            if response.stop_reason == "end_turn":
                final = self._text(response)
                print("\n" + "─" * 60)
                print(final)
                return final

            messages.append({"role": "assistant", "content": response.content})
            tool_results = []

            for block in response.content:
                if block.type != "tool_use":
                    continue

                tool_name = block.name
                sub_task = block.input.get("task", "")
                specialist_key = TOOL_TO_SPECIALIST.get(tool_name)

                if not specialist_key:
                    result = f"Bilinmeyen araç: {tool_name}"
                    tool_results.append(self._result(block.id, result))
                    continue

                if tool_name in VIDEO_TOOLS:
                    if not self.cfo.approve(
                        f"Video Director: {sub_task}", VIDEO_COST_ESTIMATE
                    ):
                        result = "Video üretimi kullanıcı tarafından iptal edildi."
                        tool_results.append(self._result(block.id, result))
                        continue

                specialist = self.specialists[specialist_key]
                print(f"  👤 {specialist_key} işe alındı → {sub_task[:60]}...")

                try:
                    result = specialist.run(sub_task)
                except Exception as e:
                    result = f"Hata: {e}"

                print(f"  ✓ {specialist_key} tamamladı")
                tool_results.append(self._result(block.id, result))

            messages.append({"role": "user", "content": tool_results})

    @staticmethod
    def _text(response) -> str:
        for block in response.content:
            if hasattr(block, "text"):
                return block.text
        return ""

    @staticmethod
    def _result(tool_use_id: str, content: str) -> dict:
        return {
            "type": "tool_result",
            "tool_use_id": tool_use_id,
            "content": content,
        }
