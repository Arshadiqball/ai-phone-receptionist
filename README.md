# AI Phone Receptionist

A phone receptionist for a business that already has a service list and a diary. Complex wording is transferred instead of answered.

Turn a caller's words into an explanation, a booked free slot, or a transfer.

## Features

- A matching service returns that service's approved summary.
- A booking uses the first free slot and never invents one.
- Words you mark as complex transfer the call.
- A full diary returns no_slot.

## Quick start

```bash
python ai_phone_receptionist.py
python test_ai_phone_receptionist.py
```

## Example

```python
from ai_phone_receptionist import handle_call
print(handle_call('book an appointment', [{'name':'Audit','keywords':['audit'],'summary':'A paid review.'}], [{'id':'tue-10','free':True}], ['legal'])['action'])
```

## How it fits together

The utterance is matched against your keyword list first. Booking looks only at slots you marked free. The transfer list is yours, so a billing dispute can be handed to a person.

## Limits

This does not place a phone call or hold a line. Pass it the transcript from your telephony provider.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
