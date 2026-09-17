-- Grand Chronology Text Files SQLite Index - Query Companion
-- Target database: gc_text_files.sqlite

--------------------------------------------------------------------------------
-- 0) Database inventory
--------------------------------------------------------------------------------
SELECT type, name
FROM sqlite_master
WHERE type IN ('table', 'view', 'index', 'trigger')
ORDER BY type, name;

--------------------------------------------------------------------------------
-- 1) Build metadata
--------------------------------------------------------------------------------
SELECT key, value
FROM index_metadata
ORDER BY key;

--------------------------------------------------------------------------------
-- 2) Corpus count
--------------------------------------------------------------------------------
SELECT COUNT(*) AS indexed_session_files
FROM sessions;

--------------------------------------------------------------------------------
-- 3) Counts by source format
--------------------------------------------------------------------------------
SELECT source_format, file_extension, COUNT(*) AS n
FROM sessions
GROUP BY source_format, file_extension
ORDER BY source_format, file_extension;

--------------------------------------------------------------------------------
-- 4) Counts by generation folder and topic folder
--------------------------------------------------------------------------------
SELECT source_format, generation_folder, topic_folder, archive_status, COUNT(*) AS n
FROM sessions
GROUP BY source_format, generation_folder, topic_folder, archive_status
ORDER BY source_format, generation_folder, topic_folder, archive_status;

--------------------------------------------------------------------------------
-- 5) Most recent sessions by ISO timestamp
--------------------------------------------------------------------------------
SELECT source_format, generation_folder, topic_folder, session_date, topic,
       ai_generated_title, conversation_id, filename, timestamp_iso8601
FROM sessions
WHERE timestamp_iso8601 IS NOT NULL
ORDER BY timestamp_iso8601 DESC
LIMIT 25;

--------------------------------------------------------------------------------
-- 6) Files with incomplete extracted metadata
--------------------------------------------------------------------------------
SELECT source_format, notes, COUNT(*) AS n
FROM sessions
WHERE metadata_quality <> 'complete'
GROUP BY source_format, notes
ORDER BY source_format, n DESC, notes;

SELECT source_format, metadata_quality, relative_path, notes
FROM sessions
WHERE metadata_quality <> 'complete'
ORDER BY source_format, metadata_quality, relative_path;

--------------------------------------------------------------------------------
-- 7) Duplicate ISO timestamps
--------------------------------------------------------------------------------
SELECT timestamp_iso8601, COUNT(*) AS n
FROM sessions
WHERE timestamp_iso8601 IS NOT NULL
GROUP BY timestamp_iso8601
HAVING n > 1
ORDER BY n DESC, timestamp_iso8601;

--------------------------------------------------------------------------------
-- 8) Duplicate checksums
--------------------------------------------------------------------------------
SELECT sha256, COUNT(*) AS n
FROM sessions
GROUP BY sha256
HAVING n > 1
ORDER BY n DESC, sha256;

--------------------------------------------------------------------------------
-- 9) Duplicate checksum file paths
--------------------------------------------------------------------------------
SELECT sha256, relative_path
FROM sessions
WHERE sha256 IN (
    SELECT sha256
    FROM sessions
    GROUP BY sha256
    HAVING COUNT(*) > 1
)
ORDER BY sha256, relative_path;

--------------------------------------------------------------------------------
-- 10) Blank or missing central fields
--------------------------------------------------------------------------------
SELECT source_format, relative_path, topic, ai_generated_title, timestamp_iso8601
FROM sessions
WHERE NULLIF(TRIM(COALESCE(topic, '')), '') IS NULL
   OR NULLIF(TRIM(COALESCE(ai_generated_title, '')), '') IS NULL
   OR NULLIF(TRIM(COALESCE(timestamp_iso8601, '')), '') IS NULL
ORDER BY source_format, relative_path;

--------------------------------------------------------------------------------
-- 11) Timestamp convention counts
--------------------------------------------------------------------------------
SELECT source_format, timestamp_convention, timestamp_convention_status,
       timestamp_consistency_status, current_convention_status,
       timestamp_iso_precision, timestamp_timezone_abbrev,
       timestamp_utc_offset, timestamp_closing_request_present, COUNT(*) AS n
FROM sessions
GROUP BY source_format, timestamp_convention, timestamp_convention_status,
         timestamp_consistency_status, current_convention_status,
         timestamp_iso_precision, timestamp_timezone_abbrev,
         timestamp_utc_offset, timestamp_closing_request_present
ORDER BY source_format, timestamp_convention, timestamp_convention_status,
         timestamp_consistency_status, current_convention_status,
         timestamp_iso_precision, timestamp_timezone_abbrev,
         timestamp_utc_offset, timestamp_closing_request_present;

--------------------------------------------------------------------------------
-- 12) Files not matching the current timestamp convention
--------------------------------------------------------------------------------
SELECT source_format, relative_path, timestamp_convention, timestamp_convention_status,
       timestamp_consistency_status, current_convention_status, timestamp_iso_precision,
       timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_iso8601
FROM sessions
WHERE current_convention_status <> 'current'
ORDER BY source_format, relative_path;

--------------------------------------------------------------------------------
-- 13) Monthly counts
--------------------------------------------------------------------------------
SELECT source_format, substr(session_date, 1, 7) AS year_month, COUNT(*) AS n
FROM sessions
WHERE session_date IS NOT NULL
GROUP BY source_format, substr(session_date, 1, 7)
ORDER BY source_format, year_month;

--------------------------------------------------------------------------------
-- 14) Full-text search example
-- Replace the MATCH expression with the desired term or phrase.
--------------------------------------------------------------------------------
SELECT s.relative_path, s.topic, s.ai_generated_title
FROM sessions_fts AS f
JOIN sessions AS s ON s.id = f.rowid
WHERE sessions_fts MATCH '"inflationary epoch"'
ORDER BY s.timestamp_iso8601;

--------------------------------------------------------------------------------
-- 15) Full-text search within a topic folder
--------------------------------------------------------------------------------
SELECT s.relative_path, s.topic, s.ai_generated_title
FROM sessions_fts AS f
JOIN sessions AS s ON s.id = f.rowid
WHERE sessions_fts MATCH 'radiocarbon'
  AND s.topic_folder = 'GC PREHISTORY'
ORDER BY s.timestamp_iso8601;

--------------------------------------------------------------------------------
-- 16) Export-ready catalog view
--------------------------------------------------------------------------------
SELECT source_format, file_extension, generation_folder, topic_folder,
       archive_status, session_date, topic, conversation_title,
       ai_generated_title, conversation_id, assistant, developer, user_name,
       filename, relative_path, timestamp_iso8601, timestamp_timezone_abbrev,
       timestamp_utc_offset, timestamp_iso_precision, timestamp_convention,
       timestamp_convention_status, timestamp_consistency_status,
       current_convention_status, sha256
FROM sessions
ORDER BY generation_folder, topic_folder, timestamp_iso8601, filename;

--------------------------------------------------------------------------------
-- 17) Exact Conversation ID lookup
-- Replace the synthetic UUID with the exact canonical Conversation ID.
--------------------------------------------------------------------------------
SELECT relative_path, topic, conversation_title, ai_generated_title,
       conversation_id, timestamp_iso8601
FROM sessions
WHERE conversation_id = 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee'
ORDER BY relative_path;
