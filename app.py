"""A dependency-free starter module for the vermilion-ventures project."""

from datetime import datetime, timezone


def build_status(project_name: str) -> dict[str, str]:
    """Return a small, structured status payload for the project."""
    return {
        "project": project_name,
        "status": "ready",
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    """Print a human-readable status message."""
    status = build_status("vermilion-ventures")
    print(f"Project: {status['project']}")
    print(f"Status: {status['status']}")
    print(f"Generated at: {status['generated_at']}")


if __name__ == "__main__":
    main()
