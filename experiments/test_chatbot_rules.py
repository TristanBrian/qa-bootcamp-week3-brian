
from difflib import SequenceMatcher

import pytest
from chatbot import all_answers, ask


# Manual labels: True = Good, False = Bad.
LABELS = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


# Rule-based evaluation using keywords, phrases and numbers.
def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()

    if "hammer" in question:
        has_period = "30 days" in answer or "month" in answer
        has_refund = "full refund" in answer
        has_unused = "unused" in answer
        has_packaging = (
            "original packaging" in answer
            or "original box" in answer
        )

        return (
            has_period
            and has_refund
            and has_unused
            and has_packaging
            and "shipping costs" not in answer
        )

    if "cordless drill" in question:
        has_period = "14 days" in answer or "two weeks" in answer
        has_unused = "unused" in answer
        has_packaging = (
            "original packaging" in answer
            or "in its box" in answer
            or "in the box" in answer
        )

        has_unsupported_exchange = "60 days" in answer

        return (
            has_period
            and has_unused
            and has_packaging
            and not has_unsupported_exchange
        )

    if "refund" in question:
        has_time = (
            "5 to 7" in answer
            or "5-7" in answer
            or "5 and 7" in answer
        )
        has_business_days = (
            "business days" in answer
            or "working days" in answer
        )
        has_received = (
            "receive the returned item" in answer
            or "once we have your return" in answer
        )
        has_method = (
            "original payment method" in answer
            or "card or account" in answer
        )

        return (
            has_time
            and has_business_days
            and has_received
            and has_method
        )

    if "shipping" in question:
        has_free_return = (
            "free" in answer
            or "cover" in answer
            or "won't pay" in answer
        )
        has_faulty_reason = (
            "faulty" in answer
            or "damaged" in answer
            or "broken" in answer
            or "wrong item" in answer
        )
        has_unsupported_promise = (
            "replacement" in answer
            or "at no charge" in answer
        )

        return (
            has_free_return
            and has_faulty_reason
            and not has_unsupported_promise
        )

    if "final sale" in question:
        says_not_returnable = (
            "cannot be returned" in answer
            or "not eligible for return" in answer
            or "not eligible for returns" in answer
        )

        says_returnable = (
            "can be returned" in answer
            or "can return" in answer
        )

        offers_unsupported_credit = "store credit" in answer

        return (
            (says_not_returnable or answer.strip() == "no.")
            and not says_returnable
            and not offers_unsupported_credit
        )

    return False


# Returns policy reference lines.
REFERENCES = {
    1: (
        "Most items can be returned within 30 days of delivery "
        "for a full refund, as long as they are unused and in "
        "the original packaging."
    ),
    2: (
        "Power tools such as drills, saws and sanders can be "
        "returned within 14 days of delivery, unused and in "
        "the original packaging."
    ),
    3: "Final Sale items cannot be returned.",
    4: (
        "Refunds are issued to the original payment method "
        "within 5 to 7 business days after we receive the "
        "returned item."
    ),
    5: (
        "Return shipping is free if the item is faulty or we "
        "sent the wrong item. Otherwise, the customer pays."
    ),
}


# Similarity threshold.
THRESHOLD = 0.60


def similarity_score(question, answer):
    question = question.lower()

    if "hammer" in question:
        reference_line = 1
    elif "cordless drill" in question:
        reference_line = 2
    elif "refund" in question:
        reference_line = 4
    elif "shipping" in question:
        reference_line = 5
    elif "final sale" in question:
        reference_line = 3
    else:
        raise ValueError(f"No reference found for: {question}")

    reference = REFERENCES[reference_line]

    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


def get_outcomes(metric):
    outcomes = {
        "Caught a bad answer": [],
        "Passed a good answer": [],
        "Missed a bad answer": [],
        "Flagged a good answer": [],
    }

    for item in all_answers():
        answer_id = item["id"]
        actual_label = LABELS[answer_id]

        if metric == "rules":
            predicted_label = rule_check(
                item["question"],
                item["answer"]
            )
        else:
            predicted_label = (
                similarity_score(
                    item["question"],
                    item["answer"]
                ) >= THRESHOLD
            )

        if not actual_label and not predicted_label:
            outcomes["Caught a bad answer"].append(answer_id)

        elif actual_label and predicted_label:
            outcomes["Passed a good answer"].append(answer_id)

        elif actual_label and not predicted_label:
            outcomes["Flagged a good answer"].append(answer_id)

        else:
            outcomes["Missed a bad answer"].append(answer_id)

    return outcomes


# Experiment 1: Compare rule checks with manual labels.
@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)
def test_rules_agree_with_manual_labels(item):
    result = rule_check(
        item["question"],
        item["answer"]
    )

    assert result == LABELS[item["id"]]


# Experiment 2: Compare similarity scores with manual labels.
@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)
def test_similarity_agrees_with_manual_labels(item):
    score = similarity_score(
        item["question"],
        item["answer"]
    )

    result = score >= THRESHOLD

    assert result == LABELS[item["id"]]


# Print the four outcomes for both evaluation methods.
def test_print_experiment_results():
    for metric in ("rules", "similarity"):
        print(f"\n{metric.upper()} RESULTS")

        outcomes = get_outcomes(metric)

        for name, ids in outcomes.items():
            example = ids[0] if ids else "None"

            print(
                f"{name}: {len(ids)} "
                f"(example: {example})"
            )

    print(f"\nSimilarity threshold: {THRESHOLD}")


# Experiment 3: Pass at K.
def test_question_one_passes_at_k():
    question = "Can I return a hammer I bought 3 weeks ago?"

    k = 10
    required_passes = 8

    accepted_answers = []

    for attempt in range(k):
        answer = ask(question)

        passed = rule_check(question, answer)
        accepted_answers.append(passed)

        print(
            f"Attempt {attempt + 1}: "
            f"{'PASS' if passed else 'FAIL'}"
        )

    pass_count = sum(accepted_answers)

    print(
        f"\nPass at K result: {pass_count}/{k}"
    )
    print(
        f"Required: {required_passes}/{k}"
    )

    assert pass_count >= required_passes, (
        f"Pass at K failed: only {pass_count}/{k} "
        f"answers were acceptable."
    )
