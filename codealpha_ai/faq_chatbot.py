"""FAQ chatbot based on token preprocessing and cosine similarity."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import json
import math
import re
from pathlib import Path
from typing import Iterable, List, Mapping, Sequence


STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "can",
    "do",
    "for",
    "how",
    "i",
    "in",
    "is",
    "my",
    "of",
    "on",
    "or",
    "the",
    "to",
    "what",
    "where",
}

SYNONYMS: Mapping[str, str] = {
    "change": "reset",
    "forgot": "reset",
    "lost": "reset",
    "bill": "invoice",
    "billing": "invoice",
    "receipt": "invoice",
    "help": "support",
}


@dataclass(frozen=True)
class FAQEntry:
    question: str
    answer: str


@dataclass(frozen=True)
class ChatbotResponse:
    answer: str
    score: float
    matched_question: str | None


def tokenize(text: str) -> List[str]:
    raw_tokens = re.findall(r"[a-z0-9]+", text.lower())
    tokens = [SYNONYMS.get(token, token) for token in raw_tokens if token not in STOP_WORDS]
    return tokens


def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    if not left or not right:
        return 0.0

    overlap = set(left) & set(right)
    numerator = sum(left[token] * right[token] for token in overlap)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


class FAQChatbot:
    def __init__(
        self,
        faqs: Sequence[FAQEntry],
        *,
        fallback_answer: str = "I could not find a confident FAQ match. Please rephrase the question.",
    ) -> None:
        if not faqs:
            raise ValueError("At least one FAQ entry is required.")

        self.faqs = list(faqs)
        self.fallback_answer = fallback_answer
        self._question_vectors = [Counter(tokenize(entry.question)) for entry in self.faqs]

    @classmethod
    def from_json(cls, path: str | Path) -> "FAQChatbot":
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        entries = [FAQEntry(question=item["question"], answer=item["answer"]) for item in payload["faqs"]]
        return cls(entries)

    def answer(self, question: str, *, threshold: float = 0.2) -> ChatbotResponse:
        query_vector = Counter(tokenize(question))
        best_score = 0.0
        best_entry: FAQEntry | None = None

        for entry, vector in zip(self.faqs, self._question_vectors):
            score = cosine_similarity(query_vector, vector)
            if score > best_score:
                best_score = score
                best_entry = entry

        if best_entry is None or best_score < threshold:
            return ChatbotResponse(self.fallback_answer, best_score, None)

        return ChatbotResponse(best_entry.answer, best_score, best_entry.question)


def load_faqs(path: str | Path) -> List[FAQEntry]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return [FAQEntry(question=item["question"], answer=item["answer"]) for item in payload["faqs"]]


def build_chatbot_from_records(records: Iterable[Mapping[str, str]]) -> FAQChatbot:
    return FAQChatbot([FAQEntry(question=row["question"], answer=row["answer"]) for row in records])
