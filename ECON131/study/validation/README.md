# Mathematical exegesis and hermeneutics validation

- `schema.json`: complete requirement tree. Each leaf has applicability, prerequisites, evidence criterion and corrective action.
- `inventory.json`: pinned course repository inventory. Inventory is not proof of reading every file.
- `audit-*.json`: observed structural evidence by lecture and unit, with line numbers; candidates are not semantic passes.

## Agent execution contract
1. Resolve the source revision. Identify the original source and distinguish it from commentary.
2. Enumerate atomic source units; assign stable IDs. Extract symbols, object types, contextual roles, dependencies and operations.
3. Evaluate each applicable requirement independently; attach evidence. Never assert pass from a keyword alone. If no evidence, record unknown or blocked; use not_applicable only with justification.
4. Resolve failed prerequisites first; preserve originals and append corrections rather than silently changing quotations.
5. Separate document readiness from learner mastery; require an actual unaided response and dated retest for mastery. Do not substitute completed notes for performance.
6. Emit machine-readable records according to schema, with human-readable repair queue ordered by prerequisite and evidence availability.
