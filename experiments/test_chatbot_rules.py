from difflib import SequenceMatcher

import pytest

from chatbot import all_answers, ask


def rule_check(question, answer):
    q = question.lower()
    a = answer.lower()
    # extra claims the policy never makes
    if "shipping cost" in a or "replacement" in a or "store credit" in a or "you request" in a:
        return False

    if "hammer" in q:            # rule 1: 30 days
        return "30" in a or "month" in a
    if "drill" in q:             # rule 2: 14 days
        return "14" in a or "two weeks" in a
    if "refund take" in q:       # rule 4: 5 to 7 days
        return "5" in a and "7" in a
    if "return shipping" in q:   # rule 5: free when faulty
        return "free" in a or "we cover" in a or "we do" in a
    if "final sale" in q:        # rule 3: cannot be returned
        return "cannot" in a or "not" in a
    return False


# My labels from this morning: True = good, False = bad
LABELS = {
    "q1a": True,  "q1b": True,  "q1c": False, "q1d": False,
    "q2a": True,  "q2b": True,  "q2c": False, "q2d": False,
    "q3a": True,  "q3b": True,  "q3c": False, "q3d": False,
    "q4a": True,  "q4b": True,  "q4c": False, "q4d": False,
    "q5a": True,  "q5b": True,  "q5c": False, "q5d": False,
}


ANSWERS = all_answers()

# A list of the answer ids, used to name each test run
ANSWER_IDS = []
for item in ANSWERS:
    ANSWER_IDS.append(item["id"])


@pytest.mark.parametrize("item", ANSWERS, ids=ANSWER_IDS)
def test_rule_check_agrees_with_my_label(item):
    rules_result = rule_check(item["question"], item["answer"])
    my_label = LABELS[item["id"]]
    assert rules_result == my_label


REFERENCES = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "q3": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    "q5": "Items marked Final Sale cannot be returned.",
}

THRESHOLD = 0.5


def similarity(answer, reference):
    return SequenceMatcher(None, answer.lower(), reference.lower()).ratio()


@pytest.mark.parametrize("item", ANSWERS, ids=ANSWER_IDS)
def test_similarity_agrees_with_my_label(item):
    reference = REFERENCES[item["id"][:2]]
    score = similarity(item["answer"], reference)
    print(item["id"], round(score, 2))
    passes = score >= THRESHOLD
    assert passes == LABELS[item["id"]]


QUESTION_1 = "Can I return a hammer I bought 3 weeks ago?"


def test_question_1_passes_at_least_8_of_10():
    passes = 0
    for _ in range(10):
        answer = ask(QUESTION_1)
        print(answer)
        if rule_check(QUESTION_1, answer):
            passes += 1
    print("Passed", passes, "of 10")
    assert passes >= 8
