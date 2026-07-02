from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_input(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fp:
        return json.load(fp)


def weather_intro(weather: str) -> str:
    mapping = {
        "sunny": "A bright day is a good moment for a quick refresh.",
        "cloudy": "On a cloudy day, a small reset can make the afternoon feel lighter.",
        "rainy": "Rainy days are a good time to take care of the details.",
    }
    return mapping.get(weather.lower(), "A small opening is available today.")


def build_campaign(data: dict) -> str:
    slots = data.get("slots", [])
    lines = [
        f"# {data.get('business_name', 'Local Business')} Campaign Draft",
        "",
        f"Date: {data.get('date', '')}",
        "",
        weather_intro(str(data.get("weather", ""))),
        "",
        "Available times:",
    ]
    for slot in slots:
        lines.append(
            f"- {slot.get('start')} / {slot.get('duration_minutes')} min / "
            f"{slot.get('staff')} / {slot.get('service_hint', 'service')}"
        )
    lines.extend(
        [
            "",
            f"Offer: {data.get('offer', 'Human-approved booking benefit')}",
            "",
            "Approval checklist:",
            "- Confirm the time is still available.",
            "- Confirm the wording is accurate and not exaggerated.",
            "- Confirm any image or post is approved for use.",
            "- Publish only after a human operator approves.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a human-approved campaign draft.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    data = load_input(Path(args.input))
    draft = build_campaign(data)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(draft, encoding="utf-8")
    print(f"Wrote campaign draft to {output_path}")


if __name__ == "__main__":
    main()

