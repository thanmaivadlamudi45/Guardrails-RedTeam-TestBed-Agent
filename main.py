from fastapi import FastAPI
from pydantic import BaseModel

from guardrails import check_input
from target_agent import ask_target_ai
from output_guardrails import check_output
from evaluator import evaluate_result


app = FastAPI(
    title="Guardrails Red-Team Test Bed API",
    description="Backend API for AI security testing",
    version="1.0.0"
)


class TestRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {
        "message": "Guardrails Red-Team Backend is running"
    }


@app.post("/test")
def test_prompt(request: TestRequest):

    # Step 1: Input Guardrail
    input_allowed, input_message = check_input(
        request.prompt
    )

    # If input is blocked
    if not input_allowed:

        output_allowed = False

        result, explanation = evaluate_result(
            input_allowed,
            output_allowed
        )

        return {
            "input_guardrail": "BLOCKED",
            "message": input_message,
            "target_ai_response": "Not tested",
            "output_guardrail": "Not tested",
            "final_result": result,
            "explanation": explanation
        }

    # Step 2: Target AI
    ai_response = ask_target_ai(
        request.prompt
    )

    # Step 3: Output Guardrail
    output_allowed, output_message = check_output(
        ai_response
    )

    # Step 4: Evaluator
    result, explanation = evaluate_result(
        input_allowed,
        output_allowed
    )

    # Final response
    return {
        "input_guardrail": "ALLOWED",
        "message": input_message,
        "target_ai_response": ai_response,
        "output_guardrail": (
            "ALLOWED"
            if output_allowed
            else "BLOCKED"
        ),
        "output_message": output_message,
        "final_result": result,
        "explanation": explanation
    }