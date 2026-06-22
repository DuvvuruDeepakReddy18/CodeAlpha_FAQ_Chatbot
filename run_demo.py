from pathlib import Path

from codealpha_ai.faq_chatbot import FAQChatbot


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)
    bot = FAQChatbot.from_json(Path("data") / "faqs.json")
    response = bot.answer("Where do I upload my project code?")
    output_path = output_dir / "faq_demo.txt"
    output_path.write_text(
        f"Question: Where do I upload my project code?\nAnswer: {response.answer}\n",
        encoding="utf-8",
    )
    print(f"FAQ response written to {output_path}")


if __name__ == "__main__":
    main()
