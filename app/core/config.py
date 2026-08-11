from pathlib import Path
import yaml


BASE_DIR = Path(__file__).resolve().parents[2]

CONFIG_PATH = BASE_DIR / "config" / "config.yaml"


with open(CONFIG_PATH, "r") as file:
    config = yaml.safe_load(file)


MODEL_PATH = (
    BASE_DIR
    / config["model"]["artifact_path"]
)