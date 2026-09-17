PRAGMA foreign_keys = ON;
PRAGMA user_version = 5;

CREATE TABLE index_metadata (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
) WITHOUT ROWID;

CREATE TABLE sessions (
    id INTEGER PRIMARY KEY,
    generation_folder TEXT NOT NULL,
    topic_folder TEXT NOT NULL,
    collection_folder TEXT,
    archive_status TEXT NOT NULL,
    topic TEXT,
    conversation_title TEXT,
    ai_generated_title TEXT,
    assistant TEXT,
    developer TEXT,
    user_name TEXT,
    chat_url TEXT,
    conversation_id TEXT,
    file_extension TEXT NOT NULL,
    source_format TEXT NOT NULL,
    filename TEXT NOT NULL,
    relative_path TEXT NOT NULL UNIQUE,
    absolute_path TEXT NOT NULL UNIQUE,
    timestamp_text TEXT,
    timestamp_rfc2822 TEXT,
    timestamp_iso8601 TEXT,
    unix_timestamp INTEGER,
    timestamp_timezone_abbrev TEXT,
    timestamp_utc_offset TEXT,
    timestamp_iso_precision TEXT,
    timestamp_closing_request_present INTEGER NOT NULL,
    timestamp_convention TEXT NOT NULL,
    timestamp_convention_status TEXT NOT NULL,
    timestamp_consistency_status TEXT NOT NULL,
    current_convention_status TEXT NOT NULL,
    session_date TEXT,
    filename_timestamp TEXT,
    file_size_bytes INTEGER NOT NULL,
    file_modified_at TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    line_count INTEGER NOT NULL,
    word_count INTEGER NOT NULL,
    char_count INTEGER NOT NULL,
    user_turns INTEGER NOT NULL,
    assistant_turns INTEGER NOT NULL,
    body_text TEXT NOT NULL,
    metadata_quality TEXT NOT NULL,
    notes TEXT,
    indexed_at TEXT NOT NULL
);

CREATE INDEX idx_sessions_generation_folder ON sessions(generation_folder);
CREATE INDEX idx_sessions_topic_folder ON sessions(topic_folder);
CREATE INDEX idx_sessions_collection_folder ON sessions(collection_folder);
CREATE INDEX idx_sessions_archive_status ON sessions(archive_status);
CREATE INDEX idx_sessions_file_extension ON sessions(file_extension);
CREATE INDEX idx_sessions_source_format ON sessions(source_format);
CREATE INDEX idx_sessions_topic ON sessions(topic);
CREATE INDEX idx_sessions_ai_generated_title ON sessions(ai_generated_title);
CREATE INDEX idx_sessions_conversation_id ON sessions(conversation_id);
CREATE INDEX idx_sessions_timestamp_iso8601 ON sessions(timestamp_iso8601);
CREATE INDEX idx_sessions_timestamp_convention ON sessions(timestamp_convention);
CREATE INDEX idx_sessions_timestamp_convention_status ON sessions(timestamp_convention_status);
CREATE INDEX idx_sessions_timestamp_consistency_status ON sessions(timestamp_consistency_status);
CREATE INDEX idx_sessions_current_convention_status ON sessions(current_convention_status);
CREATE INDEX idx_sessions_session_date ON sessions(session_date);
CREATE INDEX idx_sessions_filename ON sessions(filename);
CREATE INDEX idx_sessions_sha256 ON sessions(sha256);
CREATE INDEX idx_sessions_metadata_quality ON sessions(metadata_quality);

CREATE VIRTUAL TABLE sessions_fts
USING fts5(
    topic,
    conversation_title,
    ai_generated_title,
    filename,
    body_text,
    content='sessions',
    content_rowid='id',
    tokenize='unicode61'
);
