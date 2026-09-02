"""Unified, source-backed data layer for CAREERLAB."""

from data_layer.db import get_session, init_db

__all__ = ["get_session", "init_db"]
