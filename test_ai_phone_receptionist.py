import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai_phone_receptionist as m
class PhoneTests(unittest.TestCase):
    def test_booking_uses_a_free_slot(self):
        result = m.handle_call("book an appointment", [], [{"id": "mon", "free": False}, {"id": "tue", "free": True}], [])
        self.assertEqual(result, {"action": "book", "slot": "tue"})

    def test_a_full_diary_does_not_invent_a_slot(self):
        self.assertEqual(m.handle_call("appointment please", [], [{"id": "mon", "free": False}], [])["action"], "no_slot")

    def test_complex_words_transfer_and_services_are_quoted(self):
        catalog = [{"name": "Audit", "keywords": ["audit"], "summary": "A paid review."}]
        self.assertEqual(m.handle_call("I have a legal dispute", catalog, [], ["legal"])["action"], "transfer")
        explained = m.handle_call("tell me about an audit", catalog, [], ["legal"])
        self.assertEqual(explained["summary"], "A paid review.")
        with self.assertRaises(ValueError):
            m.handle_call("  ", catalog, [], [])
