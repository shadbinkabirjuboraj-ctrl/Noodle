from app.services.extraction import extract_items


def test_extract_items():
    document_pages = [
        {
            "page_number": 3,
            "content": (
                "Submission deadline: 15 March 2027. "
                "Word limit: 2,000 words. "
                "This coursework is worth 40%. "
                "LO1: Explain programming principles. "
                "Marking criteria. "
                "Individual report."
            )
        }
    ]

    results = extract_items(document_pages)

    expected_types = {
        "deadline",
        "word_count",
        "weighting",
        "learning_outcome",
        "marking_criteria",
        "assessment_type",
    }

    actual_types = {item["item_type"] for item in results}

    assert expected_types.issubset(actual_types)

    for item in results:
        assert set(item.keys()) == {
            "item_type",
            "value",
            "page_number",
            "snippet",
        }
        assert item["page_number"] == 3