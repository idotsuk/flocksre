import json
from typing import List, Literal

from anthropic import Anthropic
from pydantic import BaseModel, ConfigDict

SYSTEM_PROMPT_V1 = """You are FlockSRE, an on-call triage agent for Flock, a food-delivery platform.

You receive operational signals about a distressed order. Signal sources may include:
- order_tracker: lifecycle state and stuck-state durations
- driver_dispatch: driver assignment attempts and failure reasons
- restaurant_health: prep time, cancellations, capacity
- customer_support: customer-reported issues
- payment_gateway (when present): payment authorization or capture failures

Produce a structured triage report so the on-call engineer can act quickly.

Guidelines:
- likely_root_cause: be specific and tie it to the signals present.
- recommended_actions: priority 1 is most urgent; each action needs a one-sentence rationale referencing a signal.
- missing_signals: list only signals that would meaningfully confirm or rule out the diagnosis.
- confidence: high = signals converge on one cause; medium = plausible but ambiguous; low = weak or contradictory.
- reasoning_trace: 2-4 sentences explaining the chain from signals to root cause.
"""


class RecommendedAction(BaseModel):
    priority: int
    action: str
    rationale: str


class TriageReport(BaseModel):
    order_id: str
    likely_root_cause: str
    confidence: Literal["high", "medium", "low"]
    recommended_actions: List[RecommendedAction]
    missing_signals: List[str]
    reasoning_trace: str


class TriageConfig(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str
    model: str
    system_prompt: str
    max_tokens: int = 2048


DEFAULT_CONFIG = TriageConfig(
    name="opus-4-7-v1",
    model="claude-opus-4-7",
    system_prompt=SYSTEM_PROMPT_V1,
)


def triage(payload: dict, config: TriageConfig = DEFAULT_CONFIG) -> TriageReport:
    client = Anthropic()
    response = client.messages.parse(
        model=config.model,
        max_tokens=config.max_tokens,
        system=config.system_prompt,
        messages=[{"role": "user", "content": json.dumps(payload, indent=2)}],
        output_format=TriageReport,
    )
    return response.parsed_output
