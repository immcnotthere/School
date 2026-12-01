---
schema_version: 1
kind: learning_event_contract
course: AM20
---
# Learning event storage contract

## Canonical source
Markdown YAML frontmatter is the authoritative append-only event ledger. Each lecture register owns its events; concept articles reference checkpoint IDs and the register rather than duplicating events. YAML nested arrays are machine-readable; Obsidian's native Properties editor may not display nested objects cleanly, so use Source mode or a parser. The Markdown body contains readable instructional content. Do not edit generated progress files or claim a database is connected.

## Event schema v1
Required keys: event_id (globally unique stable string), event_type, logged_at (ISO 8601 offset-aware), occurred_at (nullable exact response time), timestamp_basis, duration_seconds (nullable nonnegative integer), topic, checkpoint_ids (string array), prerequisite_ids, downstream_ids, prompt, response (verbatim or explicitly identified transcription), assistance, outcome, evidence_scope, cognitive_nodes, diagnosis_status, observed_errors, failure_mechanism, observed_strengths, insight, remediation, retest_due (nullable ISO date), retest_result, mastery_change. Unknown values are null, not zero. Use explicit evidence before diagnosing. A retest is a new event referencing the original ID via optional prior_event_id. Corrections are new events with optional supersedes_event_id, not erased history.

## Database projection
One row per event; use event_id as idempotent primary key. Document ID/course/lecture inherited from frontmatter. PostgreSQL example (not deployed):

```sql
CREATE TABLE learning_events (
  event_id text PRIMARY KEY,
  document_id text NOT NULL,
  source_path text NOT NULL,
  course text NOT NULL,
  lecture integer NOT NULL,
  logged_at timestamptz NOT NULL,
  occurred_at timestamptz,
  event_type text NOT NULL,
  outcome text NOT NULL,
  checkpoint_ids text[] NOT NULL,
  retest_due date,
  payload jsonb NOT NULL
);
CREATE INDEX learning_events_checkpoint_idx ON learning_events USING gin(checkpoint_ids);
CREATE INDEX learning_events_due_idx ON learning_events(course, retest_due);
CREATE INDEX learning_events_payload_idx ON learning_events USING gin(payload);
```

Store full event in payload; ingest with parameterized upsert by event_id. CSV projection uses one row per event, ISO timestamps, JSON arrays for multivalued fields, blank for null; a normalized event_checkpoint table is an optional alternative. YAML remains source of truth; CSV/PostgreSQL are rebuildable derived views. No live database or importer has been installed by this schema document.

## log: protocol
Append a new event to the relevant document frontmatter, preserve verbatim observation, mark exact occurrence time unknown unless supplied, preserve dependency IDs, distinguish observation from inference, and return a concise diagnostic report after successful commit. Do not automatically change mastery. Use established stable IDs and avoid duplicated events. If the lecture is uncertain, use null/explicit unresolved topic rather than inventing a checkpoint.
