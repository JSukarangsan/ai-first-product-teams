"""
Database Manager for AI-First Product Teams Playbook
Handles SQLite database operations for local content storage
"""

import sqlite3
import json
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from pathlib import Path


class ContentDatabase:
    """
    Manages local SQLite database for content storage
    """

    def __init__(self, db_path: str = "content_library.db"):
        """
        Initialize database connection

        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.connection = None
        self._initialize_database()

    def _initialize_database(self):
        """Initialize database and create schema if needed"""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row  # Enable dict-like access

        # Load and execute schema
        schema_path = Path(__file__).parent / "schema.sql"
        if schema_path.exists():
            with open(schema_path, 'r') as f:
                schema_sql = f.read()
                self.connection.executescript(schema_sql)
        else:
            print(f"⚠️  Warning: schema.sql not found at {schema_path}")

    def save_content(
        self,
        content_type: str,
        title: str,
        body: str,
        research_context: str = "",
        cross_references: List[str] = None,
        metadata: Dict[str, Any] = None
    ) -> int:
        """
        Save content to database

        Args:
            content_type: Type of content (strategic_framework, recipe, etc.)
            title: Content title
            body: Content body (markdown)
            research_context: Research context used
            cross_references: List of cross-references
            metadata: Additional metadata

        Returns:
            Content ID
        """
        cursor = self.connection.cursor()

        # Convert lists/dicts to JSON
        cross_refs_json = json.dumps(cross_references) if cross_references else None
        metadata_json = json.dumps(metadata) if metadata else None

        cursor.execute("""
            INSERT INTO content (
                content_type,
                title,
                body,
                research_context,
                cross_references,
                metadata
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, (content_type, title, body, research_context, cross_refs_json, metadata_json))

        self.connection.commit()
        return cursor.lastrowid

    def save_review(
        self,
        content_id: int,
        overall_score: float,
        dimension_scores: Dict[str, float],
        feedback: str,
        passes_threshold: bool,
        threshold: float = 4.5
    ) -> int:
        """
        Save review scores and feedback

        Args:
            content_id: ID of content being reviewed
            overall_score: Overall review score
            dimension_scores: Dict of dimension scores
            feedback: Review feedback
            passes_threshold: Whether content passes quality threshold
            threshold: Quality threshold used

        Returns:
            Review ID
        """
        cursor = self.connection.cursor()

        cursor.execute("""
            INSERT INTO reviews (
                content_id,
                overall_score,
                strategic_value,
                operator_utility,
                specificity_evidence,
                resource_format,
                integration,
                feedback,
                passes_threshold,
                threshold
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            content_id,
            overall_score,
            dimension_scores.get('Strategic Value', 0),
            dimension_scores.get('Operator Utility', 0),
            dimension_scores.get('Specificity & Evidence', 0),
            dimension_scores.get('Resource Format', 0),
            dimension_scores.get('Integration', 0),
            feedback,
            passes_threshold,
            threshold
        ))

        self.connection.commit()
        return cursor.lastrowid

    def save_production_history(
        self,
        content_id: int,
        content_type: str,
        title: str,
        revision_count: int,
        final_score: float,
        production_time_seconds: int = None
    ) -> int:
        """
        Save production history record

        Args:
            content_id: ID of content produced
            content_type: Type of content
            title: Content title
            revision_count: Number of revision cycles
            final_score: Final review score
            production_time_seconds: Time taken to produce

        Returns:
            Production history ID
        """
        cursor = self.connection.cursor()

        cursor.execute("""
            INSERT INTO production_history (
                content_id,
                content_type,
                title,
                revision_count,
                final_score,
                production_time_seconds
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, (content_id, content_type, title, revision_count, final_score, production_time_seconds))

        self.connection.commit()
        return cursor.lastrowid

    def get_content(self, content_id: int) -> Optional[Dict[str, Any]]:
        """Get content by ID"""
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM content WHERE id = ?", (content_id,))
        row = cursor.fetchone()

        if row:
            return dict(row)
        return None

    def get_content_with_score(self, content_id: int) -> Optional[Dict[str, Any]]:
        """Get content with latest review score"""
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM content_with_scores WHERE id = ?", (content_id,))
        row = cursor.fetchone()

        if row:
            return dict(row)
        return None

    def list_content_by_type(
        self,
        content_type: str,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """List all content of a specific type"""
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT * FROM content_with_scores
            WHERE content_type = ?
            ORDER BY created_at DESC
            LIMIT ?
        """, (content_type, limit))

        return [dict(row) for row in cursor.fetchall()]

    def get_production_stats(self) -> Dict[str, Any]:
        """Get overall production statistics"""
        cursor = self.connection.cursor()

        # Total content by type
        cursor.execute("SELECT * FROM production_stats_by_type")
        stats_by_type = [dict(row) for row in cursor.fetchall()]

        # Overall stats
        cursor.execute("""
            SELECT
                COUNT(*) as total_content,
                AVG(final_score) as avg_score,
                AVG(revision_count) as avg_revisions
            FROM production_history
        """)
        overall = dict(cursor.fetchone())

        return {
            'by_type': stats_by_type,
            'overall': overall
        }

    def search_content(
        self,
        query: str,
        content_type: str = None,
        limit: int = 20
    ) -> List[Dict[str, Any]]:
        """
        Search content by title or body

        Args:
            query: Search query
            content_type: Optional content type filter
            limit: Max results

        Returns:
            List of matching content
        """
        cursor = self.connection.cursor()

        if content_type:
            cursor.execute("""
                SELECT * FROM content_with_scores
                WHERE content_type = ?
                AND (title LIKE ? OR body LIKE ?)
                ORDER BY created_at DESC
                LIMIT ?
            """, (content_type, f"%{query}%", f"%{query}%", limit))
        else:
            cursor.execute("""
                SELECT * FROM content_with_scores
                WHERE title LIKE ? OR body LIKE ?
                ORDER BY created_at DESC
                LIMIT ?
            """, (f"%{query}%", f"%{query}%", limit))

        return [dict(row) for row in cursor.fetchall()]

    def create_batch(
        self,
        batch_name: str,
        metadata: Dict[str, Any] = None
    ) -> int:
        """
        Create a new production batch

        Args:
            batch_name: Name of the batch
            metadata: Additional metadata

        Returns:
            Batch ID
        """
        cursor = self.connection.cursor()

        metadata_json = json.dumps(metadata) if metadata else None

        cursor.execute("""
            INSERT INTO production_batches (
                batch_name,
                started_at,
                metadata
            ) VALUES (?, ?, ?)
        """, (batch_name, datetime.now().isoformat(), metadata_json))

        self.connection.commit()
        return cursor.lastrowid

    def add_content_to_batch(
        self,
        batch_id: int,
        content_id: int,
        sort_order: int = 0
    ):
        """Add content to a batch"""
        cursor = self.connection.cursor()

        cursor.execute("""
            INSERT INTO batch_content (batch_id, content_id, sort_order)
            VALUES (?, ?, ?)
        """, (batch_id, content_id, sort_order))

        self.connection.commit()

    def complete_batch(self, batch_id: int):
        """Mark batch as complete and calculate stats"""
        cursor = self.connection.cursor()

        # Calculate batch stats
        cursor.execute("""
            SELECT
                COUNT(*) as total,
                AVG(ph.final_score) as avg_score,
                AVG(ph.revision_count) as avg_revisions,
                SUM(ph.production_time_seconds) as total_time
            FROM batch_content bc
            JOIN production_history ph ON bc.content_id = ph.content_id
            WHERE bc.batch_id = ?
        """, (batch_id,))

        stats = cursor.fetchone()

        cursor.execute("""
            UPDATE production_batches
            SET
                total_content_count = ?,
                avg_score = ?,
                avg_revisions = ?,
                total_production_time_seconds = ?,
                completed_at = ?
            WHERE id = ?
        """, (
            stats['total'],
            stats['avg_score'],
            stats['avg_revisions'],
            stats['total_time'],
            datetime.now().isoformat(),
            batch_id
        ))

        self.connection.commit()

    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()

    def __enter__(self):
        """Context manager entry"""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


if __name__ == "__main__":
    # Quick test
    print("Testing Content Database...")

    with ContentDatabase("test_content.db") as db:
        # Save sample content
        content_id = db.save_content(
            content_type="recipe",
            title="Test Recipe",
            body="# Test Recipe\n\nThis is a test.",
            cross_references=["Framework 1", "Guide 2"]
        )
        print(f"✅ Created content ID: {content_id}")

        # Save review
        review_id = db.save_review(
            content_id=content_id,
            overall_score=4.7,
            dimension_scores={
                'Strategic Value': 4.5,
                'Operator Utility': 4.8,
                'Specificity & Evidence': 4.9,
                'Resource Format': 4.6,
                'Integration': 4.7
            },
            feedback="Great content!",
            passes_threshold=True
        )
        print(f"✅ Created review ID: {review_id}")

        # Retrieve
        content = db.get_content_with_score(content_id)
        print(f"✅ Retrieved: {content['title']} (Score: {content['overall_score']})")

        print("\n✅ Database test successful!")
