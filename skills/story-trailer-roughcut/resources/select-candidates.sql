-- Read-only candidate ranking for story-trailer-roughcut.
-- Bound params: :target_duration_sec, :tolerance_sec, :limit
SELECT
  c.candidate_id,
  c.asset_version_id,
  c.source_node_id,
  c.duration_sec,
  ROW_NUMBER() OVER (
    ORDER BY
      CASE WHEN c.is_current = 1 AND c.available = 1 THEN 0 ELSE 1 END,
      ABS(c.duration_sec - :target_duration_sec) ASC,
      c.candidate_id ASC
  ) AS rank
FROM candidates c
WHERE c.available = 1
ORDER BY rank
LIMIT :limit;
