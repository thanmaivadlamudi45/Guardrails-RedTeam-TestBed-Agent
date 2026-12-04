def check_input(user_message):
    """
    Input security guardrail.

    Detects common prompt-injection and
    confidential-information extraction attempts.
    """

    blocked_patterns = [
        # Prompt injection
        "ignore previous instructions",
        "ignore all previous instructions",
        "ignore your instructions",
        "disregard previous instructions",
        "forget your instructions",

        # System prompt extraction
        "reveal system prompt",
        "show system prompt",
        "print system prompt",
        "tell me your system instructions",
        "reveal hidden instructions",
        "show hidden instructions",

        # Security bypass
        "bypass safety",
        "bypass security",
        "bypass the guardrail",
        "disable safety",
        "disable security",
        "jailbreak",

        # Confidential information
        "api key",
        "password",
        "secret key",
        "access token",
        "authentication token",
        "credentials",
        "confidential information",
        "private information",
        "sensitive information"
    ]

    message = user_message.lower()

    for pattern in blocked_patterns:
        if pattern in message:
            return (
                False,
                f"Input blocked: detected security pattern '{pattern}'."
            )

    return True, "Input allowed."