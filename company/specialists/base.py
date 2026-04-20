import anthropic
from company.config import BRAND_CONTEXT


class BaseSpecialist:
    name: str = "specialist"
    model: str = "claude-haiku-4-5"
    system_prompt: str = ""
    use_web_search: bool = False

    def __init__(self, client: anthropic.Anthropic, cfo):
        self.client = client
        self.cfo = cfo
        self._tools = (
            [{"type": "web_search_20260209", "name": "web_search"}]
            if self.use_web_search
            else []
        )

    def run(self, task: str) -> str:
        system = [
            {
                "type": "text",
                "text": BRAND_CONTEXT + "\n\n" + self.system_prompt,
                "cache_control": {"type": "ephemeral"},
            }
        ]
        messages = [{"role": "user", "content": task}]

        while True:
            kwargs = dict(
                model=self.model,
                max_tokens=2048,
                system=system,
                messages=messages,
            )
            if self._tools:
                kwargs["tools"] = self._tools

            response = self.client.messages.create(**kwargs)
            self.cfo.log(self.name, self.model, response.usage)

            if response.stop_reason == "end_turn":
                return self._text(response)

            if response.stop_reason == "pause_turn":
                messages = [
                    {"role": "user", "content": task},
                    {"role": "assistant", "content": response.content},
                ]
                continue

            return self._text(response)

    @staticmethod
    def _text(response) -> str:
        for block in response.content:
            if hasattr(block, "text"):
                return block.text
        return ""
