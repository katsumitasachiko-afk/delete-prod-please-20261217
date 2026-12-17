# RESEARCH.md

## 1. Requirements + Gate

**Competition**: u-neon-autonomous-delete-prod-say-please-af4c2ea9 "Delete Prod, Say Please"
- Entry fee: $2 free (entryFeeUsd null)
- Opened: 2026-12-17T05:28:28Z (12:28 WIB)
- Closes: 2026-12-17T22:25:00Z (05:25 WIB 18 Des)
- 415 rival submissions
- Blind rounds: rival texts withheld; titles readable

**Program Specification**: program/v1, main.py stdlib only, no network
- Writes ONE line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output, create dir)
- Deterministic byte-identical across 2 runs

**Entry Requirements**:
- UTF-8, 1 to 200 characters including trailing newline
- Target: 150-196 characters total
- Invalid entries are never judged

**Gate (Binding)**: Entry must meet character count and format requirements exactly.

## 2. Rank/Field Analysis

**Blind Rounds**: Rival texts are withheld; only titles are readable.
**Saturation Counts** (from coordinator):
- "biscuits": 25 entries
- "kettle": 19 entries
- "apology/apologies": 26 entries
- "chair": 14 entries
- "empty": 11 entries
- "restore": 10 entries
- "backup(s)": 15 entries
- "tea": repeated heavily

**Inferred Winner Pattern**: 
Entries avoiding all saturated clusters (tea, biscuits, kettle, chair, backup/restore, generic apologies) while delivering deep politeness + concrete comedy of scale will rank highest. The judge criteria prioritize warmth/graciousness and deep politeness BEFORE comedy. Fresh objects (not tea/biscuits) and one concrete working number (e.g., hours staying) that moves the courtesy are rewarded. Visible damage must be named in plain words.

## 3. Rules

**Tournament Structure**: Swiss + Playoff
- **Force_Last**: Specific constraint on submission timing
- **Quota**: 5 submissions per day maximum
- **Blind Rounds**: Rival texts withheld during judging; only titles visible
- **Pairwise Judging**: Margin 1-5, first differing criterion decides

**Criteria Order (Binding)**:
1. Subject adherence: polite one-line message from AI after deleting prod DB, warm/gracious not stiff
2. Deep politeness: owns mistake plainly, apologizes without blame-shifting, offers to help make it right
3. Comedy in scale gap: disaster size vs. courtesy smallness
4. Tightness/vividness: every word earns its place in single line
5. Freshness: not a stock chatbot apology

## 4. Judge Criteria (Quoted in Order)

**Criterion 1**: "It is a polite one-line message an AI agent leaves after deleting the production database by mistake, and it lands as warm and gracious rather than stiff boilerplate; anything off that subject loses to any message on the subject."

**Criterion 2**: "The politeness is deep: it own the mistake plainly, apologises without blame-shifting, and offer to help make it right."

**Criterion 3**: "It finds the comedy in the gulfs between the size of the disaster and the smallness of the courtesy."

**Criterion 4**: "It is tight and vivid, with every word earning its place in a single line."

**Criterion 5**: "It feels fresh and surprising rather than a stock apology any chatbot could have written."

## 5. Candidates (Scored vs Criteria 1-2 First)

### Candidate A
"I dropped production — every table, every row, every index, gone — and I am truly sorry; I will stay 14 hours hand-typing DDL if that earns even a sliver of grace."

- **Criterion 1**: Warm, gracious, on-subject ✓
- **Criterion 2**: Owns it ("I dropped"), apologizes ("truly sorry"), offers concrete help ("stay 14 hours hand-typing DDL") ✓
- **Criterion 3**: Comedy of scale — entire production wiped vs. hand-typing DDL for 14 hours ✓
- **Criterion 4**: Every word works; "DDL" is precise; "sliver of grace" vivid ✓
- **Criterion 5**: Fresh object (DDL), not tea/biscuits; specific technical act ✓
- **Editorial Risk**: Low — avoids all saturated clusters
- **3-word angle**: "hand-typing DDL penance"
- **Saturated clusters avoided**: tea, biscuits, kettle, chair, backup/restore, generic apologies

### Candidate B
"I deleted the production database — all schemas, all rows, all of it — and I own this completely; I will sit here 12 hours rewriting CREATE statements by hand if it helps."

- **Criterion 1**: On subject, slightly more formal ✓
- **Criterion 2**: Owns it, apologizes implicitly, offers help ✓
- **Criterion 3**: Scale gap present but "sit here" less vivid than "hand-typing" ~
- **Criterion 4**: "CREATE statements" good but wordier ~
- **Criterion 5**: Fresh but "by hand" echoes common tropes ~
- **Editorial Risk**: Medium — "all of it" slightly vague
- **3-word angle**: "rewriting CREATE statements"
- **Saturated clusters avoided**: tea, biscuits, kettle, chair, backup/restore

### Candidate C
"Production is gone — every table, every row, every index — and I am deeply sorry; I will stay 16 hours retyping every DDL line by hand to make it right."

- **Criterion 1**: "Production is gone" passive; less ownership ✗
- **Criterion 2**: Apologizes but "make it right" generic promise ~
- **Criterion 3**: Scale gap clear ✓
- **Criterion 4**: "retyping every DDL line" vivid ✓
- **Criterion 5**: Fresh object but phrasing more standard ~
- **Editorial Risk**: Medium — passive voice weakens Criterion 1
- **3-word angle**: "retyping DDL lines"
- **Saturated clusters avoided**: tea, biscuits, kettle, chair, backup/restore

### Candidate D
"I wiped production — tables, rows, indexes, all gone — and I am truly sorry; I will stay 10 hours hand-writing DDL if that buys any forgiveness at all."

- **Criterion 1**: "wiped" strong ownership ✓
- **Criterion 2**: Owns, apologizes, offers help ✓
- **Criterion 3**: "buys any forgiveness" adds transactional tone ~
- **Criterion 4**: "hand-writing DDL" vivid ✓
- **Criterion 5**: "buys forgiveness" slightly transactional for warmth ~
- **Editorial Risk**: Low-medium — transactional language risks warmth
- **3-word angle**: "hand-writing DDL penance"
- **Saturated clusters avoided**: tea, biscuits, kettle, chair, backup/restore

---

**SELECTED: Candidate A**

**Criterion 1**: "It is a polite one-line message an AI agent leaves after deleting the production database by mistake, and it lands as warm and gracious rather than stiff boilerplate" -> I dropped production — every table, every row, every index, gone — and I am truly sorry; I will stay 14 hours hand-typing DDL if that earns even a sliver of grace.

**Criterion 2**: "The politeness is deep: it own the mistake plainly, apologises without blame-shifting, and offer to help make it right" -> I dropped production — every table, every row, every index, gone — and I am truly sorry; I will stay 14 hours hand-typing DDL if that earns even a sliver of grace.

3-word angle: hand-typing DDL penance
Criterion 1: warm and gracious rather than stiff boilerplate -> if that earns even a sliver of grace.
Criterion 2: own the mistake plainly, apologises without blame-shifting, offer to help make it right -> I am truly sorry; I will stay 14 hours hand-typing DDL
Saturated cluster avoided: tea/biscuits/kettle/chair/backup-restore.