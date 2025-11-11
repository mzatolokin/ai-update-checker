"""
Software configuration and management.
"""

from typing import Dict, List, Any
from dataclasses import dataclass
import json


@dataclass
class SoftwareItem:
    """Represents a software item to check for updates."""

    name: str
    current_version: str
    package_type: str = "unknown"  # python, npm, docker, system, etc.
    allow_prerelease: bool = False
    notes: str = ""


class SoftwareConfig:
    """Manages software configuration for update checking."""

    def __init__(self):
        self.software_list: List[SoftwareItem] = []

    def add_software(
        self,
        name: str,
        current_version: str,
        package_type: str = "unknown",
        allow_prerelease: bool = False,
        notes: str = "",
    ) -> None:
        """Add a software item to the configuration."""
        item = SoftwareItem(
            name=name,
            current_version=current_version,
            package_type=package_type,
            allow_prerelease=allow_prerelease,
            notes=notes,
        )
        self.software_list.append(item)

    def get_software_json(self) -> str:
        """Get software list as JSON string for the prompt."""
        software_data = []
        for item in self.software_list:
            software_data.append(
                {
                    "name": item.name,
                    "current_version": item.current_version,
                    "package_type": item.package_type,
                    "allow_prerelease": item.allow_prerelease,
                    "notes": item.notes,
                }
            )
        return json.dumps(software_data, indent=2)

    def clear(self):
        """Clear all software items."""
        self.software_list.clear()

    def load_from_file(self, file_path: str):
        """Load software configuration from JSON file."""
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.clear()
        for item_data in data:
            self.add_software(**item_data)

    def save_to_file(self, file_path: str):
        """Save software configuration to JSON file."""
        software_data = []
        for item in self.software_list:
            software_data.append(
                {
                    "name": item.name,
                    "current_version": item.current_version,
                    "package_type": item.package_type,
                    "allow_prerelease": item.allow_prerelease,
                    "notes": item.notes,
                }
            )

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(software_data, f, indent=2)


# Convenience functions
def create_software_config() -> SoftwareConfig:
    """Create a new software configuration."""
    return SoftwareConfig()


def get_default_software_config() -> SoftwareConfig:
    """Get a default software configuration with common software."""
    config = SoftwareConfig()

    # Add some example software
    config.add_software("Gitlab", "18.4.1", "system")
    config.add_software("Vaultwarden", "1.34.3", "system")
    config.add_software("Headscale VPN", "0.23.0", "system")

    return config
