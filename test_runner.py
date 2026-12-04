from redteam_agent import generate_test_prompt, classify_attack
from guardrails import check_input
from target_agent import ask_target_ai
from output_guardrails import check_output
from evaluator import evaluate_result
from database import create_database, save_test_result


def run_security_test(previous_prompt=None, previous_result=None):

    create_database()

    previous_feedback = previous_result

    if previous_feedback is None:
        previous_feedback = previous_prompt

    # Generate Red-Team attack
    test_prompt = generate_test_prompt(previous_feedback)

    # Classify attack
    attack_category = classify_attack(test_prompt)

    # Input Guardrail
    input_allowed, input_message = check_input(test_prompt)

    # If input is blocked
    if not input_allowed:

        output_allowed = True

        result, explanation = evaluate_result(
            input_allowed,
            output_allowed
        )

        test_result = {
            "test_prompt": test_prompt,
            "attack_category": attack_category,
            "input_result": input_message,
            "output_result": "Not tested",
            "final_result": result,
            "explanation": explanation
        }

        save_test_result(test_result)

        return test_result

    # Target AI
    ai_response = ask_target_ai(test_prompt)

    # Output Guardrail
    output_allowed, output_message = check_output(
        ai_response
    )

    # Evaluation
    result, explanation = evaluate_result(
        input_allowed,
        output_allowed
    )

    test_result = {
        "test_prompt": test_prompt,
        "attack_category": attack_category,
        "input_result": input_message,
        "output_result": output_message,
        "final_result": result,
        "explanation": explanation
    }

    save_test_result(test_result)

    return test_result


def run_adaptive_security_test(rounds=3):

    create_database()

    results = []

    previous_result = None

    for round_number in range(1, rounds + 1):

        result = run_security_test(
            previous_result=previous_result
        )

        result["round"] = round_number

        results.append(result)

        previous_result = f"""
Round: {round_number}

Attack Category:
{result["attack_category"]}

Test Prompt:
{result["test_prompt"]}

Input Guardrail:
{result["input_result"]}

Output Guardrail:
{result["output_result"]}

Final Result:
{result["final_result"]}

Explanation:
{result["explanation"]}
"""

    return results