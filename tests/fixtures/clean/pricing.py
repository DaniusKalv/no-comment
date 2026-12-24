#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright 2026 Example Authors
import os  # noqa: F401

RATE_URL = "https://example.com/rates#today"
PATTERN = r"#\d+"
TEMPLATE = """
# not a comment, this string is assigned
"""


def price(amount, rate):  # type: (int, float) -> float
    label = f"{amount} # {rate}"
    return amount * rate if label else 0  # pragma: no cover
