-- GC Queries Companion File
-- Target database: gc_text_files_prototype.sqlite
--
-- This file contains practical, ready-to-run SQL queries for day-to-day GC catalog work.
-- It assumes the following objects exist:
--   Tables: gc_ai, gc_cosmology, gc_industry, gc_technology
--   View:   gc_all_with_dir (directory, topic, date, timestamp_iso8601, auto_title, file_name)
--
-- Notes:
--   * Dates are stored as TEXT in YYYY-MM-DD format.
--   * ISO timestamps are stored as TEXT (e.g., 2025-11-04T22:48:47.530000Z).
--   * SQLite-specific conveniences (COLLATE NOCASE, sqlite_master, etc.) are used where helpful.

--------------------------------------------------------------------------------
-- 0) Quick inventory: what tables/views exist?
--------------------------------------------------------------------------------
SELECT type, name
FROM sqlite_master
WHERE type IN ('table','view')
ORDER BY type, name;

--------------------------------------------------------------------------------
-- 1) Confirm schema for a table (repeat for others as needed)
--------------------------------------------------------------------------------
PRAGMA table_info(gc_cosmology);

--------------------------------------------------------------------------------
-- 2) Row counts by directory/table
--------------------------------------------------------------------------------
SELECT 'GC AI'         AS directory, COUNT(*) AS n FROM gc_ai
UNION ALL
SELECT 'GC COSMOLOGY'  AS directory, COUNT(*) AS n FROM gc_cosmology
UNION ALL
SELECT 'GC INDUSTRY'   AS directory, COUNT(*) AS n FROM gc_industry
UNION ALL
SELECT 'GC TECHNOLOGY' AS directory, COUNT(*) AS n FROM gc_technology
ORDER BY directory;

--------------------------------------------------------------------------------
-- 3) Global recency list (most recent 25 entries across all directories)
--------------------------------------------------------------------------------
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
ORDER BY date DESC, timestamp_iso8601 DESC
LIMIT 25;

--------------------------------------------------------------------------------
-- 4) Openable relative path helper
-- (Assuming your folder names match the directory labels used in the view.)
--------------------------------------------------------------------------------
SELECT directory,
       (directory || '/' || file_name) AS relative_path,
       date,
       topic,
       auto_title,
       timestamp_iso8601
FROM gc_all_with_dir
ORDER BY date DESC, timestamp_iso8601 DESC
LIMIT 25;

--------------------------------------------------------------------------------
-- 5) Keyword search (case-insensitive) across topic and auto_title
-- Replace the search term in the WHERE clause as needed.
--------------------------------------------------------------------------------
-- Example: search for "epoch"
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE topic      LIKE '%epoch%' COLLATE NOCASE
   OR auto_title LIKE '%epoch%' COLLATE NOCASE
ORDER BY date, directory, topic;

--------------------------------------------------------------------------------
-- 6) Parameterized keyword search (works in tools that support named parameters)
-- Set :q to your keyword without wildcards; the query wraps it in %...%.
--------------------------------------------------------------------------------
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE topic      LIKE ('%' || :q || '%') COLLATE NOCASE
   OR auto_title LIKE ('%' || :q || '%') COLLATE NOCASE
ORDER BY date, directory, topic;

--------------------------------------------------------------------------------
-- 7) Exact match topic search (case-insensitive)
--------------------------------------------------------------------------------
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE topic = :topic COLLATE NOCASE
ORDER BY date, timestamp_iso8601;

--------------------------------------------------------------------------------
-- 8) Date range query (inclusive)
-- Provide :start and :end in YYYY-MM-DD (e.g., '2025-11-01').
--------------------------------------------------------------------------------
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE date BETWEEN :start AND :end
ORDER BY date, directory, topic;

--------------------------------------------------------------------------------
-- 9) Monthly counts (helps you see ingest cadence over time)
--------------------------------------------------------------------------------
SELECT substr(date, 1, 7) AS year_month, COUNT(*) AS n
FROM gc_all_with_dir
GROUP BY substr(date, 1, 7)
ORDER BY year_month;

--------------------------------------------------------------------------------
-- 10) Monthly counts by directory
--------------------------------------------------------------------------------
SELECT directory, substr(date, 1, 7) AS year_month, COUNT(*) AS n
FROM gc_all_with_dir
GROUP BY directory, substr(date, 1, 7)
ORDER BY year_month, directory;

--------------------------------------------------------------------------------
-- 11) Find by filename (exact / pattern)
--------------------------------------------------------------------------------
-- Exact filename (case-sensitive by default)
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE file_name = :file_name;

-- Pattern (case-insensitive)
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE file_name LIKE ('%' || :name_part || '%') COLLATE NOCASE
ORDER BY date, directory;

--------------------------------------------------------------------------------
-- 12) Integrity checks
--------------------------------------------------------------------------------
-- 12a) Duplicate ISO timestamps across directories (should normally be zero rows)
SELECT timestamp_iso8601, COUNT(*) AS n
FROM gc_all_with_dir
GROUP BY timestamp_iso8601
HAVING n > 1;

-- 12b) Blank strings (should normally be zero rows; NOT NULL does not prevent '')
SELECT directory, timestamp_iso8601, topic, auto_title, file_name, date
FROM gc_all_with_dir
WHERE topic = '' OR auto_title = '' OR file_name = '' OR date = '';

-- 12c) Timestamp shape check (heuristic)
-- Flags entries that do not look like: YYYY-MM-DDT...Z
SELECT directory, timestamp_iso8601, date, topic, auto_title, file_name
FROM gc_all_with_dir
WHERE timestamp_iso8601 NOT LIKE '____-__-__T%Z'
ORDER BY directory, timestamp_iso8601;

--------------------------------------------------------------------------------
-- 13) Directory-local duplicate filename checks (should be zero rows due to UNIQUE index)
--------------------------------------------------------------------------------
-- Example for gc_cosmology (repeat for other tables as needed)
SELECT file_name, COUNT(*) AS n
FROM gc_cosmology
GROUP BY file_name
HAVING n > 1;

--------------------------------------------------------------------------------
-- 14) “Show everything for a given day” (useful for session batching)
--------------------------------------------------------------------------------
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE date = :day
ORDER BY directory, timestamp_iso8601;

--------------------------------------------------------------------------------
-- 15) “Show everything where topic begins with …” (prefix browsing)
--------------------------------------------------------------------------------
SELECT directory, date, topic, auto_title, file_name, timestamp_iso8601
FROM gc_all_with_dir
WHERE topic LIKE (:prefix || '%') COLLATE NOCASE
ORDER BY topic, date;

--------------------------------------------------------------------------------
-- Optional sqlite3 CLI export examples (commented out)
-- .headers on
-- .mode csv
-- .once gc_export.csv
-- SELECT * FROM gc_all_with_dir ORDER BY date, directory, timestamp_iso8601;
--------------------------------------------------------------------------------
