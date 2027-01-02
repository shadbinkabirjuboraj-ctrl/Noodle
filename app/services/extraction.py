import re

def extract_items(document_pages):
    extracted_items = []

    for x in document_pages:
        page_number = x["page_number"]
        content = x["content"]

        # For deadline extractions
        deadline_pattern = (
            r"\b\d{1,2}\s+"
            r"(?:January|February|March|April|May|June|July|August|September|October|November|December|"
            r"Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)"
            r"\s+\d{4}\b"
            r"|\b\d{1,2}[/-]\d{1,2}[/-]\d{4}\b"
        )
        matches = re.finditer(
            deadline_pattern,
            content,
            re.IGNORECASE
        )
        for match in matches:
            extracted_items.append({
                "item_type": "deadline",
                "value": match.group(),
                "page_number": page_number,
                "snippet": content[max(0, match.start() - 60):match.end() + 60]
            })

        # For word count extractions
        word_count_pattern = (
            r"\b\d{1,3}(?:,\d{3})*\s+words?\b"
            r"|\bword\s+(?:limit|count)\s*:\s*\d{1,3}(?:,\d{3})*\b"
        )

        word_matches = re.finditer(
            word_count_pattern,
            content,
            re.IGNORECASE
        )

        for match in word_matches:
            extracted_items.append({
                "item_type": "word_count",
                "value": match.group(),
                "page_number": page_number,
                "snippet": content[max(0, match.start() - 60):match.end() + 60]
            })

        # For assessment weighting extraction
        weighting_pattern = (
            r"\b(?:weighting|worth|contributes?)\s*"
            r"(?:of\s*)?(?:the\s*)?"
            r"(?:final\s*)?(?:mark|grade)?\s*"
            r"[:\-]?\s*\d{1,3}\s*%"
            r"|\b\d{1,3}\s*%\s*(?:of\s*)?"
            r"(?:the\s*)?(?:final\s*)?(?:mark|grade|assessment)\b"
        )

        weighting_matches = re.finditer(
            weighting_pattern,
            content,
            re.IGNORECASE
        )

        for match in weighting_matches:
            extracted_items.append({
                "item_type": "weighting",
                "value": match.group(),
                "page_number": page_number,
                "snippet": content[max(0, match.start() - 60):match.end() + 60]
            })

        # For learning outcome extraction
        learning_outcome_pattern = (
            r"\b(?:learning outcomes?|LO\d+)\b"
            r"|(?:on successful completion.{0,150})"
        )

        learning_matches = re.finditer(
            learning_outcome_pattern,
            content,
            re.IGNORECASE
        )

        for match in learning_matches:
            extracted_items.append({
                "item_type": "learning_outcome",
                "value": match.group(),
                "page_number": page_number,
                "snippet": content[max(0, match.start() - 60):match.end() + 60]
            })
        # For marking criteria extraction
        marking_criteria_pattern = (
            r"\b(?:marking criteria|assessment criteria|grading criteria)\b"
            r"|(?:assessed against the following criteria)"
        )

        criteria_matches = re.finditer(
            marking_criteria_pattern,
            content,
            re.IGNORECASE
        )

        for match in criteria_matches:
            extracted_items.append({
                "item_type": "marking_criteria",
                "value": match.group(),
                "page_number": page_number,
                "snippet": content[max(0, match.start() - 60):match.end() + 60]
            })

        # For assessment type extraction
        assessment_type_pattern = (
            r"\b(?:coursework|individual report|group report|"
            r"group presentation|individual presentation|"
            r"written examination|online examination|"
            r"practical assessment|portfolio|"
            r"essay|dissertation|project)\b"
        )

        assessment_matches = re.finditer(
            assessment_type_pattern,
            content,
            re.IGNORECASE
        )

        for match in assessment_matches:
            extracted_items.append({
                "item_type": "assessment_type",
                "value": match.group(),
                "page_number": page_number,
                "snippet": content[max(0, match.start() - 60):match.end() + 60]
            })
    return extracted_items