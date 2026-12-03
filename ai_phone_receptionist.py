"""Decide what a receptionist should do with one caller utterance."""
from __future__ import annotations

def handle_call(utterance: str, catalog: list[dict], slots: list[dict], complex_terms: list[str]) -> dict:
    if not utterance.strip():
        raise ValueError("utterance is empty")
    text = utterance.lower()
    if any(term.lower() in text for term in complex_terms):
        return {"action": "transfer", "reason": "complex"}
    if "book" in text or "appointment" in text:
        slot = next((item for item in slots if item.get("free")), None)
        if slot is None:
            return {"action": "no_slot"}
        return {"action": "book", "slot": slot["id"]}
    for item in catalog:
        keys = [item["name"].lower(), *[key.lower() for key in item.get("keywords", [])]]
        if any(key and key in text for key in keys):
            return {"action": "explain", "service": item["name"], "summary": item["summary"]}
    return {"action": "clarify"}

def main() -> None:
    result = handle_call("book an appointment", [], [{"id": "tue-10", "free": True}], [])
    print(result["action"], result["slot"])

if __name__ == "__main__":
    main()
