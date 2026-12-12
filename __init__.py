"""Only explicitly registered, local plugins are used."""

from .formatlogs import top_targets
from .signatures import review


def summarize(sample, analysis):
    return {"top_targets": top_targets(analysis["timeline"]), "notes": review(sample, analysis)}
