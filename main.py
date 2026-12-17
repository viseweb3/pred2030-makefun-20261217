"""2030 prediction entry: publish the single wholesome one-liner for judging."""

from pathlib import Path

PREDICTION_2030 = (
    "By 2030, my car will drive itself, my fridge will shop itself, "
    "and I'll still walk into a room and forget why."
)
PREDICTION_LIMIT = 160


def publish_prediction() -> None:
    """Validate the prediction, then place it where the harness reads it."""
    if not 1 <= len(PREDICTION_2030) <= PREDICTION_LIMIT:
        raise ValueError(f"prediction runs {len(PREDICTION_2030)} characters")
    if PREDICTION_2030 != PREDICTION_2030.strip() or "\n" in PREDICTION_2030:
        raise ValueError("prediction must stay one clean line, unpadded")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PREDICTION_2030, encoding="utf-8")


if __name__ == "__main__":
    publish_prediction()
