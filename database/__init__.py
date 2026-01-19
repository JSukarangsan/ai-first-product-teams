"""
Database module for AI-First Product Teams Playbook
Handles local SQLite storage for content and production tracking
"""

from .db_manager import ContentDatabase

__all__ = ['ContentDatabase']
