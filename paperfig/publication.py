"""Versioned publication profiles; house recommendations are not venue certification."""
import math

PROFILES = {
    "default": {"font": "Times New Roman", "minimum_pt": 8, "maximum_pt": None, "source": "Project recommendation"},
    "nature": {"font": "Arial", "minimum_pt": 5, "maximum_pt": 7, "source": "https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/"},
    "ml": {"font": "Times New Roman", "minimum_pt": 8, "maximum_pt": None, "source": "https://icml.cc/Conferences/2024/AccessiblePapersAndTalks"},
    "ieee": {"font": "Times New Roman", "minimum_pt": 8, "maximum_pt": None, "source": "https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/"},
}
# Only the Nature range is a venue-specific standard-label range.
# Other numeric floors are configurable project recommendations.
FAMILIES = {
    "neutral": {
        "fill": "#F7F7F5",
        "stroke": "#676D70",
        "text": "#25282B"
    },
    "blue": {
        "fill": "#E3ECF5",
        "stroke": "#496A8A",
        "text": "#29455E"
    },
    "green": {
        "fill": "#E3EDE5",
        "stroke": "#4A7458",
        "text": "#294D36"
    },
    "amber": {
        "fill": "#F8EBD7",
        "stroke": "#89652F",
        "text": "#5D431F"
    },
    "purple": {
        "fill": "#ECE5F1",
        "stroke": "#765C88",
        "text": "#4D3A60"
    },
    "red": {
        "fill": "#F5E4E2",
        "stroke": "#A05250",
        "text": "#703936"
    },
    "teal": {
        "fill": "#DDEDEC",
        "stroke": "#457575",
        "text": "#294E50"
    }
}
PALETTES = {
    "classic": {},
    "architecture": {"input":"blue","contribution":"green","output":"amber","store":"purple"},
    "audit": {"input":"blue","contribution":"green","decision":"amber","store":"purple"},
    "control": {"input":"blue","contribution":"green","decision":"amber","output":"teal","store":"purple"},
    "multimodal": {"input":"blue","contribution":"amber","store":"purple","output":"green"},
    "agent": {"input":"blue","contribution":"purple","store":"amber","output":"green"},
    "theory": {"input":"blue","contribution":"green","decision":"amber","output":"purple"},
    "teaser": {"contribution":"blue"},
    "monochrome": {},
}

def options(profile="default", palette="classic", minimum_pt=None):
    if profile not in PROFILES or palette not in PALETTES:
        raise ValueError("unknown publication profile or palette")
    result = dict(PROFILES[profile], profile=profile, palette=palette)
    if minimum_pt is not None:
        if not math.isfinite(minimum_pt) or minimum_pt <= 0:
            raise ValueError("minimum font size must be positive and finite")
        if result["maximum_pt"] is not None and not result["minimum_pt"] <= minimum_pt <= result["maximum_pt"]:
            raise ValueError("minimum outside profile label range")
        result["minimum_pt"] = minimum_pt
    return result

def node_colors(role, palette):
    if palette == "classic":
        family = "green" if role == "contribution" else "neutral"
    else:
        family = PALETTES[palette].get(role, "neutral")
    return FAMILIES[family]
