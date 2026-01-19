-- AI-First Product Teams Playbook - Content Database Schema
-- SQLite database for local development and content storage

-- Content table (stores all content types)
CREATE TABLE IF NOT EXISTS content (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content_type TEXT NOT NULL CHECK(content_type IN (
        'strategic_framework',
        'role_playbook',
        'how_to_guide',
        'artifact',
        'recipe'
    )),
    title TEXT NOT NULL,
    subtitle TEXT,
    body TEXT NOT NULL,
    research_context TEXT,
    cross_references TEXT,  -- JSON array of references
    metadata TEXT,  -- JSON object for flexible data
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Reviews table (stores review scores and feedback)
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content_id INTEGER NOT NULL,
    reviewer_agent TEXT DEFAULT 'ReviewerAgentV2',
    overall_score REAL NOT NULL,
    strategic_value REAL,
    operator_utility REAL,
    specificity_evidence REAL,
    resource_format REAL,
    integration REAL,
    feedback TEXT,
    passes_threshold BOOLEAN,
    threshold REAL DEFAULT 4.5,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (content_id) REFERENCES content(id) ON DELETE CASCADE
);

-- Production history (tracks content production workflow)
CREATE TABLE IF NOT EXISTS production_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content_id INTEGER NOT NULL,
    content_type TEXT NOT NULL,
    title TEXT NOT NULL,
    revision_count INTEGER DEFAULT 0,
    final_score REAL,
    curator_agent TEXT DEFAULT 'CuratorAgentV2',
    writer_agent TEXT DEFAULT 'WriterAgentV2',
    reviewer_agent TEXT DEFAULT 'ReviewerAgentV2',
    production_time_seconds INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (content_id) REFERENCES content(id) ON DELETE CASCADE
);

-- Library index (for cross-referencing and navigation)
CREATE TABLE IF NOT EXISTS library_index (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content_id INTEGER NOT NULL,
    content_type TEXT NOT NULL,
    title TEXT NOT NULL,
    summary TEXT,
    keywords TEXT,  -- Comma-separated keywords for search
    parent_id INTEGER,  -- For hierarchical organization
    sort_order INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (content_id) REFERENCES content(id) ON DELETE CASCADE,
    FOREIGN KEY (parent_id) REFERENCES library_index(id) ON DELETE SET NULL
);

-- Cross-references table (explicit relationships between content)
CREATE TABLE IF NOT EXISTS cross_references (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_content_id INTEGER NOT NULL,
    to_content_id INTEGER NOT NULL,
    reference_type TEXT CHECK(reference_type IN (
        'see_also',
        'learn_more',
        'quick_start',
        'strategic_context',
        'example',
        'prerequisite'
    )),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (from_content_id) REFERENCES content(id) ON DELETE CASCADE,
    FOREIGN KEY (to_content_id) REFERENCES content(id) ON DELETE CASCADE,
    UNIQUE(from_content_id, to_content_id, reference_type)
);

-- Production batches (track batch production runs)
CREATE TABLE IF NOT EXISTS production_batches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    batch_name TEXT NOT NULL,
    total_content_count INTEGER DEFAULT 0,
    avg_score REAL,
    avg_revisions REAL,
    total_production_time_seconds INTEGER,
    started_at DATETIME,
    completed_at DATETIME,
    metadata TEXT  -- JSON object for batch-specific data
);

-- Batch content mapping (which content belongs to which batch)
CREATE TABLE IF NOT EXISTS batch_content (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    batch_id INTEGER NOT NULL,
    content_id INTEGER NOT NULL,
    sort_order INTEGER DEFAULT 0,
    FOREIGN KEY (batch_id) REFERENCES production_batches(id) ON DELETE CASCADE,
    FOREIGN KEY (content_id) REFERENCES content(id) ON DELETE CASCADE,
    UNIQUE(batch_id, content_id)
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_content_type ON content(content_type);
CREATE INDEX IF NOT EXISTS idx_content_title ON content(title);
CREATE INDEX IF NOT EXISTS idx_content_created ON content(created_at);
CREATE INDEX IF NOT EXISTS idx_reviews_content ON reviews(content_id);
CREATE INDEX IF NOT EXISTS idx_reviews_score ON reviews(overall_score);
CREATE INDEX IF NOT EXISTS idx_production_content ON production_history(content_id);
CREATE INDEX IF NOT EXISTS idx_production_type ON production_history(content_type);
CREATE INDEX IF NOT EXISTS idx_library_type ON library_index(content_type);
CREATE INDEX IF NOT EXISTS idx_library_parent ON library_index(parent_id);
CREATE INDEX IF NOT EXISTS idx_cross_ref_from ON cross_references(from_content_id);
CREATE INDEX IF NOT EXISTS idx_cross_ref_to ON cross_references(to_content_id);
CREATE INDEX IF NOT EXISTS idx_batch_content_batch ON batch_content(batch_id);
CREATE INDEX IF NOT EXISTS idx_batch_content_content ON batch_content(content_id);

-- Triggers to auto-update timestamps
CREATE TRIGGER IF NOT EXISTS update_content_timestamp
AFTER UPDATE ON content
FOR EACH ROW
BEGIN
    UPDATE content SET updated_at = CURRENT_TIMESTAMP WHERE id = OLD.id;
END;

-- Views for common queries

-- Content with latest review scores
CREATE VIEW IF NOT EXISTS content_with_scores AS
SELECT
    c.id,
    c.content_type,
    c.title,
    c.body,
    c.created_at,
    c.updated_at,
    r.overall_score,
    r.passes_threshold,
    r.feedback,
    r.created_at as review_date
FROM content c
LEFT JOIN reviews r ON c.id = r.content_id
WHERE r.id IS NULL OR r.id = (
    SELECT id FROM reviews
    WHERE content_id = c.id
    ORDER BY created_at DESC
    LIMIT 1
);

-- Production statistics by content type
CREATE VIEW IF NOT EXISTS production_stats_by_type AS
SELECT
    content_type,
    COUNT(*) as total_pieces,
    AVG(revision_count) as avg_revisions,
    AVG(final_score) as avg_score,
    AVG(production_time_seconds) as avg_production_time,
    MIN(created_at) as first_produced,
    MAX(created_at) as last_produced
FROM production_history
GROUP BY content_type;

-- Library navigation view (hierarchical structure)
CREATE VIEW IF NOT EXISTS library_navigation AS
SELECT
    li.id,
    li.content_id,
    li.content_type,
    li.title,
    li.summary,
    li.parent_id,
    li.sort_order,
    p.title as parent_title,
    (SELECT COUNT(*) FROM library_index WHERE parent_id = li.id) as child_count
FROM library_index li
LEFT JOIN library_index p ON li.parent_id = p.id
ORDER BY li.parent_id, li.sort_order, li.title;
