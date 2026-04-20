import json
import os
from datetime import datetime
from company.config import PRICING

LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".cost_log.json")


class CFO:
    def __init__(self):
        if not os.path.exists(LOG_FILE):
            self._write([])

    def log(self, agent_name: str, model: str, usage) -> float:
        pricing = PRICING.get(model, {"input": 3.00, "output": 15.00})
        input_tokens = getattr(usage, "input_tokens", 0)
        output_tokens = getattr(usage, "output_tokens", 0)
        cache_read = getattr(usage, "cache_read_input_tokens", 0)

        cost = (
            (input_tokens * pricing["input"] / 1_000_000)
            + (output_tokens * pricing["output"] / 1_000_000)
            + (cache_read * pricing["input"] * 0.1 / 1_000_000)
        )

        entry = {
            "ts": datetime.now().isoformat(),
            "agent": agent_name,
            "model": model,
            "input": input_tokens,
            "output": output_tokens,
            "cache_read": cache_read,
            "cost_usd": round(cost, 6),
        }

        log = self._read()
        log.append(entry)
        self._write(log)
        return cost

    def summary(self) -> str:
        log = self._read()
        if not log:
            return "Henüz harcama yok."

        total = sum(e["cost_usd"] for e in log)
        by_agent: dict = {}
        for e in log:
            by_agent.setdefault(e["agent"], 0.0)
            by_agent[e["agent"]] += e["cost_usd"]

        lines = ["💰 CFO Harcama Raporu", f"Toplam: ${total:.4f}"]
        for agent, cost in sorted(by_agent.items(), key=lambda x: -x[1]):
            lines.append(f"  {agent}: ${cost:.4f}")
        lines.append(f"Toplam işlem: {len(log)}")
        return "\n".join(lines)

    def approve(self, operation: str, estimated_cost_usd: float) -> bool:
        print(f"\n⚠️  CFO ONAYI GEREKİYOR")
        print(f"İşlem: {operation}")
        print(f"Tahmini maliyet: ${estimated_cost_usd:.2f}")
        answer = input("Onaylıyor musunuz? (e/h): ").strip().lower()
        return answer in ("e", "evet", "y", "yes")

    def _read(self) -> list:
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _write(self, data: list) -> None:
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
