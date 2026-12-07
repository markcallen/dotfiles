# Execution Templates

Reference templates — read this file only when actively creating one of these artifacts.

## 1. Issue Output Format (Strict)

Use this exact structure:

```md
### Issue #N: <Short Description>

**Severity:** <Critical|High|Medium|Low>
**User Impact:** <who is affected and how>
**Likelihood:** <High|Medium|Low>
**Time Sensitivity:** <Immediate|This sprint|Backlog>

**Problem**
Concrete explanation with file/line references and example behavior.

**Option A (Recommended)**
- Effort:
- Risk:
- Code Impact:
- Maintenance:

**Option B**
- Effort:
- Risk:
- Code Impact:
- Maintenance:

**Option C (Optional / Do Nothing)**
- Effort:
- Risk:
- Code Impact:
- Maintenance:

**Recommendation**
Explain why Option A is best based on correctness, risk, testability, and maintenance.

**Decision Request**
Proceed with: A (recommended), B, C, or alternate direction?
```

## 2. `PRD.md` Section Template

```md
## <Area / Feature Name>

### Problem
- ...

### Users / Operators
- ...

### Goals
- ...

### Non-Goals
- ...

### Requirements
- R1:

### Acceptance Criteria
- AC1:

### Constraints
- ...

### Risks
- ...

### Rollout / Migration
- ...

### Observability / Verification
- Test coverage:
- Manual verification:

### Change Log
- YYYY-MM-DD:
```
