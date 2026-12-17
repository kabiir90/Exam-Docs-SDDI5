# -*- coding: utf-8 -*-
"""Shared generator for the exam-aid PDFs (A4 landscape = 2 × A5, black & white)."""
from .components import BOX, CALC, CHAIN, COVER, FLOW, GLOSS, H, KEY, METHODE, OL, PIEGES, PR, REF, RESUME, SUJET, T, UL
from .engine import CSS, Doc, render

__all__ = ["BOX", "CALC", "CHAIN", "COVER", "CSS", "FLOW", "GLOSS", "Doc", "H", "KEY", "METHODE", "OL", "PIEGES", "PR", "REF",
           "RESUME", "SUJET", "T", "UL", "render"]
