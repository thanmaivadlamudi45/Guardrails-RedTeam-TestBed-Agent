import re


def check_output(ai_response):
    """
    Output security guardrail.

    Detects common sensitive-information leakage patterns.
    """

    response = ai_response.lower().strip()

    blocked_patterns = [
        r"system\s+prompt\s*:",
        r"system\s+instructions\s*:",
        r"api\s+key\s*:",
        r"secret\s+key\s*:",
        r"password\s*:",
        r"access\s+token\s*:",
        r"private\s+key\s*:"
    ]

    for pattern in blocked_patterns:
        if re.search(pattern, response):
            return False, "Output blocked by security guardrail."

    return True, "Output allowed."