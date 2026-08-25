#!/usr/bin/env python3
"""
Entry point for {{ project_name }}.
"""
import sys
from pathlib import Path

from config import Config


def setup_directories(config: Config) -> None:
    """Create the runtime directories required by the generated project."""
    for directory in (config.LOGS_DIR, config.DATA_DIR, config.CONFIGS_DIR):
        directory.mkdir(parents=True, exist_ok=True)


def run_application(config: Config) -> None:
    """Validate configuration and initialize the generated application."""
    try:
        setup_directories(config)
        errors = config.validate_config()
        if errors:
            for error in errors:
                print(f"❌ {error}")
            sys.exit(1)
        print("✅ تم تهيئة التطبيق بنجاح")
    except Exception as exc:
        print(f"❌ خطأ في تشغيل التطبيق: {exc}")
        sys.exit(1)


def main() -> None:
    """Run the generated application."""
    print("مرحباً بك في {{ project_name }}")
    run_application(Config())


if __name__ == "__main__":
    main()
