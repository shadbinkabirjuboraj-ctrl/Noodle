
from app.services.extraction import extract_items


def test_extract_items():
    content = (
        "Submission deadline: 15 March 2027. "
        "Word limit: 2,000 words. "
        "This coursework is worth 40%. "
        "LO1: Explain programming principles. "
        "Marking criteria. "
        "Individual report."
    )

    results = extract_items(content, 3)

    assert len(results) > 0

    for item in results:
        assert item["page_number"] == 3
        assert "item_type" in item
        assert "value" in item
        assert "snippet" in item


def test_extract_items_without_page_number():
    results = extract_items("Word limit: 2,000 words.", None)

    assert results[0]["page_number"] is None
