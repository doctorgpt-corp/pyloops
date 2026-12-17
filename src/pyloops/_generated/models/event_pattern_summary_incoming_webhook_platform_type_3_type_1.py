from enum import StrEnum


class EventPatternSummaryIncomingWebhookPlatformType3Type1(StrEnum):
    CLERK = "clerk"
    POLAR = "polar"
    STRIPE = "stripe"
    SUPABASE = "supabase"
    WORKOS = "workos"

    def __str__(self) -> str:
        return str(self.value)
