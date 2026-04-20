import sys
import os
import io
from dotenv import load_dotenv
import anthropic

# Windows terminal encoding fix
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

load_dotenv()


def main():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ ANTHROPIC_API_KEY bulunamadı. .env dosyasını kontrol et.")
        sys.exit(1)

    from company.cfo import CFO
    from company.specialists import create_all
    from company.ceo import CEO

    client = anthropic.Anthropic(api_key=api_key)
    cfo = CFO()
    specialists = create_all(client, cfo)
    ceo = CEO(client, cfo, specialists)

    if len(sys.argv) > 1:
        task = " ".join(sys.argv[1:])
    else:
        print("Urla 600 Şirket Sistemi")
        print("─" * 40)
        task = input("CEO'ya görev ver: ").strip()
        if not task:
            print("Görev boş olamaz.")
            sys.exit(1)

    ceo.run(task)

    print("\n")
    print(cfo.summary())


if __name__ == "__main__":
    main()
