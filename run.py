"""Research Pipeline — command-line entry point."""

import sys

from pipeline.orchestrator import run_pipeline
from pipeline.formatter import create_report


def _collect_subject() -> str:
    """Grab the topic from argv or prompt interactively."""
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:]).strip()
        if topic:
            return topic

    print("+------------------------------------------------------+")
    print("|              Research Pipeline v1.0                   |")
    print("|   Automated topic analysis & report generation       |")
    print("+------------------------------------------------------+")
    print()

    while True:
        topic = input("Topic to research (or 'q' to quit): ").strip()
        if topic.lower() in ("quit", "exit", "q"):
            print("Bye!")
            sys.exit(0)
        if topic:
            return topic
        print("Please type a valid topic.\n")


def main():
    """Drive the full pipeline end-to-end."""
    subject = _collect_subject()

    try:
        raw = run_pipeline(subject)
    except EnvironmentError as err:
        print(f"\nConfig error: {err}")
        sys.exit(1)
    except Exception as err:
        print(f"\nPipeline failed: {err}")
        sys.exit(1)

    print(f"\n{'~' * 55}")
    print("  Formatting report...")
    print(f"{'~' * 55}\n")

    try:
        path = create_report(subject, raw)
        print(f"Report written to: {path}")
    except Exception as err:
        print(f"Report generation failed: {err}")
        print("\nRaw pipeline output:")
        print("-" * 40)
        print(raw)
        sys.exit(1)

    print(f"\n{'~' * 55}")
    print("  Done.")
    print(f"{'~' * 55}")


if __name__ == "__main__":
    main()
