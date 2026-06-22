import unittest

from codealpha_ai.faq_chatbot import FAQChatbot, FAQEntry


class FAQChatbotTests(unittest.TestCase):
    def setUp(self):
        self.bot = FAQChatbot(
            [
                FAQEntry(
                    question="How do I reset my password?",
                    answer="Open settings, choose Security, and select Reset Password.",
                ),
                FAQEntry(
                    question="Where can I download invoices?",
                    answer="Invoices are available from the Billing page.",
                ),
                FAQEntry(
                    question="How do I contact support?",
                    answer="Use the support form or email support@example.com.",
                ),
            ]
        )

    def test_returns_best_matching_answer(self):
        response = self.bot.answer("I forgot my password. How can I change it?")

        self.assertEqual(
            response.answer,
            "Open settings, choose Security, and select Reset Password.",
        )
        self.assertGreater(response.score, 0.1)

    def test_uses_fallback_for_unrelated_question(self):
        response = self.bot.answer("What is the capital of Japan?")

        self.assertEqual(
            response.answer,
            "I could not find a confident FAQ match. Please rephrase the question.",
        )
        self.assertIsNone(response.matched_question)


if __name__ == "__main__":
    unittest.main()
