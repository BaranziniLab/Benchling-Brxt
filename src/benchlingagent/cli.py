"""Command-line entry point for BenchlingAgent."""

import logging
import os

from benchlingagent.server import main as server_main

logger = logging.getLogger("BenchlingAgent")


def main() -> None:
    log_level = os.getenv("BENCHLING_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level.upper(), logging.INFO))
    logger.info("Starting BenchlingAgent")
    server_main(log_level=log_level)


if __name__ == "__main__":
    main()
