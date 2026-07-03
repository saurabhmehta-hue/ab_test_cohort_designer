"""
Central logging configuration.
"""

import logging
import sys


def configure_logging(level: str = "INFO") -> logging.Logger:
    """
    Configure application logging.
    """

    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
        force=True,
    )

    logger = logging.getLogger("ab_test_cohort_designer")
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    return logger