"""Check model-proposed citations against a small, exact-model evidence packet."""
import json
import re

ID = re.compile(r"[A-Za-z0-9_-]+")


def decide(case, proposed):
    """Return an exact stored excerpt or abstain with a reason."""
    if not isinstance(proposed, dict) or set(proposed) != {"status", "citation", "quote"}:
        return {"status": "needs_information", "reason": "invalid_response"}
    status, citation, quote = (proposed[key] for key in ("status", "citation", "quote"))
    if (status, citation, quote) == ("needs_information", "", ""):
        return {"status": "needs_information", "reason": "model_abstained"}
    if status != "sourced_excerpt" or not isinstance(citation, str) or not ID.fullmatch(citation):
        return {"status": "needs_information", "reason": "invalid_citation"}
    exact_sources = [
        source for source in case["sources"]
        if source["id"] == citation and case["model"] and source["model"] == case["model"]
    ]
    if len(exact_sources) != 1:
        return {"status": "needs_information", "reason": "source_mismatch"}
    source = exact_sources[0]
    if quote != source["excerpt"]:
        return {"status": "needs_information", "reason": "quote_mismatch"}
    return {"status": "sourced_excerpt", "citation": citation, "quote": source["excerpt"]}


def parse(text):
    def unique_keys(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate field")
            result[key] = value
        return result

    try:
        return json.loads(text, object_pairs_hook=unique_keys)
    except (ValueError, TypeError):
        return None
