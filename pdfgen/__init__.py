# -*- coding: utf-8 -*-
"""Shared generator for the exam-aid PDFs (A4 landscape = 2 × A5, black & white)."""
from .components import BOX, CHAIN, COVER, GLOSS, H, KEY, OL, PR, T, UL
from .engine import CSS, Doc, render

__all__ = ["BOX", "CHAIN", "COVER", "CSS", "GLOSS", "Doc", "H", "KEY", "OL", "PR", "T", "UL", "render"]
