"""
MACBlock entity examples for the Diode Python SDK.

This module demonstrates three patterns for ingesting MACBlock entities:
- mac_block_minimal: Required fields only
- mac_block_extended: Common optional fields
- mac_block_explicit: Fully nested objects with all fields
"""

from netboxlabs.diode.sdk import DiodeClient
from netboxlabs.diode.sdk.ingester import (
    Entity,
    MACBlock,
    Owner,
    OwnerGroup,
    Tag,
)

TARGET = "grpc://localhost:8080/diode"
APP_NAME = "mac_block-example"
APP_VERSION = "1.0.0"
CLIENT_ID = "diode"
CLIENT_SECRET = "changeme"


def main():
    """Main execution - demonstrates ingesting a MACBlock entity."""
    with DiodeClient(
        target=TARGET,
        app_name=APP_NAME,
        app_version=APP_VERSION,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
    ) as client:
        # Choose one of the three patterns:
        mac_block = mac_block_minimal()
        # mac_block = mac_block_extended()
        # mac_block = mac_block_explicit()

        response = client.ingest(entities=[Entity(mac_block=mac_block)])
        if response.errors:
            print(f"Errors: {response.errors}")
        else:
            print("MACBlock ingested successfully")


def mac_block_minimal() -> MACBlock:
    """Create a MACBlock with only required fields using flat strings."""
    return MACBlock(
        prefix="00:1A:2B:00:00:00",
        metadata={"source": "example"},
    )


def mac_block_extended() -> MACBlock:
    """Create a MACBlock with common optional fields."""
    return MACBlock(
        prefix="00:1A:2B:00:00:00",
        metadata={"source": "example", "custom_key": "custom_value"},
        description="Example description",
        prefix_length=24,
        name="Example Name",
        enforce_unique=True,
        comments="Example comments",
    )


def mac_block_explicit() -> MACBlock:
    """Create a MACBlock with fully nested objects and all common fields."""
    return MACBlock(
        prefix="00:1A:2B:00:00:00",
        metadata={
            "source": "example",
            "custom_key": "custom_value",
            "collected_at": "2024-01-15T10:30:00Z",
        },
        description="Example description",
        comments="Example comments",
        prefix_length=24,
        name="Example Name",
        enforce_unique=True,
        owner=Owner(
            name="Example Name",
            group=OwnerGroup(name="Example Name", metadata={"source": "example"}),
            metadata={"source": "example"},
        ),
        tags=[Tag(name="production")],
    )


if __name__ == "__main__":
    main()
