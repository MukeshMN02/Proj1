import spacy
import re

nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    doc = nlp(text)

    entities = {
        "dates": [],
        "amounts": [],
        "parties": [],
        "termination_clauses": []
    }

    for ent in doc.ents:
        if ent.label_ == "DATE":
            entities["dates"].append(ent.text)

        if ent.label_ in ["MONEY"]:
            entities["amounts"].append(ent.text)

        if ent.label_ in ["ORG", "PERSON"]:
            entities["parties"].append(ent.text)

    # Simple rule-based extraction (Termination Clause)
    clause_match = re.findall(r"Termination[^.]*\.", text, re.IGNORECASE)
    entities["termination_clauses"] = clause_match

    return entities

def validate_entities(entities):
    valid = {}

    # Validate date (YYYY-MM-DD)
    import re
    date_pattern = r"\b\d{4}-\d{2}-\d{2}\b"

    valid["dates"] = [d for d in entities["dates"] if re.match(date_pattern, d)]
    if not valid["dates"]:
        valid["dates"] = entities["dates"]  # fallback

    # Validate money amounts
    money_pattern = r"^\$\d+(,\d{3})*(\.\d{2})?$"
    valid["amounts"] = [a for a in entities["amounts"] if re.match(money_pattern, a)]

    valid["parties"] = list(set(entities["parties"]))
    valid["termination_clauses"] = entities["termination_clauses"]

    return valid
