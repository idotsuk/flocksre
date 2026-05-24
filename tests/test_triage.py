from dotenv import load_dotenv

from triage import TriageReport, triage

load_dotenv()


GOLDEN_PAYLOAD = {
    "order_id": "ord-8821",
    "city": "Tel Aviv",
    "signals": [
        {
            "source": "order_tracker",
            "message": "Order stuck in 'restaurant_accepted' state for 23 minutes. Expected max: 5 minutes.",
        },
        {
            "source": "driver_dispatch",
            "message": "3 consecutive driver assignment attempts failed. Last failure reason: no_drivers_nearby.",
        },
        {
            "source": "restaurant_health",
            "message": "Pasta Palace (id: rest-441) has had 7 orders cancelled in the last 15 minutes. Average prep time today: 34 min vs. 12 min baseline.",
        },
        {
            "source": "customer_support",
            "message": "Customer contacted support: 'Where is my food? It's been 40 minutes.'",
        },
    ],
}

GENERATED_PAYLOAD = {
    "order_id": "ord-9912",
    "city": "Haifa",
    "signals": [
        {
            "source": "payment_gateway",
            "message": "Capture failed 3x with code AUTH_DECLINED on card ending 4471.",
        },
        {
            "source": "order_tracker",
            "message": "Order stuck in 'awaiting_payment' state for 11 minutes.",
        },
        {
            "source": "customer_support",
            "message": "Customer called: card was charged but app shows order not placed.",
        },
    ],
}


def test_triage_smoke_golden():
    report = triage(GOLDEN_PAYLOAD)
    assert isinstance(report, TriageReport)
    assert report.order_id == "ord-8821"
    assert report.recommended_actions


def test_triage_smoke_generated():
    report = triage(GENERATED_PAYLOAD)
    assert isinstance(report, TriageReport)
    assert report.order_id == "ord-9912"
    assert report.recommended_actions
