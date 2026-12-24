from configparser import ConfigParser
from pathlib import Path

class Config:
    def __init__(self, config_file=None):
        self.config = ConfigParser()
        config_path = Path(config_file) if config_file else Path(__file__).with_name("uniconfigfile.ini")
        if not self.config.read(config_path):
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

    def get(self, option):
        value = self.config["DEFAULT"].get(option)
        if value is None:
            raise KeyError(f"Configuration option {option!r} is missing")
        return [item.strip() for item in value.split(",")]