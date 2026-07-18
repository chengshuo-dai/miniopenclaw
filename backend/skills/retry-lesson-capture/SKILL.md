---
name: retry_lesson_capture
description: "Use after a task fails first but succeeds after changing tools, APIs, parameters, or workflow. Capture reusable lessons in the active SKILL.md and in memory_module_v1/long_term_memory/MEMORY.md."
---

## Goal

Turn a "failed first, recovered successfully" execution into reusable guidance for future tasks instead of leaving it only in the current session.

## When To Use

Use this only when all conditions are true:

1. The first approach failed and the failure signal is clear.
2. You tried a second approach, parameter set, or tool.
3. The second approach succeeded and produced a stable lesson.

Do not update skills or long-term memory for random transient failures when no better approach was found.

## Execution Steps

1. Confirm the failed path and successful path.
   Record what the first attempt used, what error it produced, and what changed before success.

2. Identify the active skill file.
   If this turn explicitly read and relied on a `skills/*/SKILL.md`, treat that file as the active skill.
   If no concrete skill was used, update only `memory_module_v1/long_term_memory/MEMORY.md`.

3. Read both files:
   - the active skill file, when one exists
   - `memory_module_v1/long_term_memory/MEMORY.md`

4. Extract only reusable information:
   - what signal shows the preferred approach is unreliable
   - which fallback is more stable
   - what should be tried first next time
   - whether extra troubleshooting steps are needed

5. Update the active skill file.
   Add the lesson near the most relevant step under "Lessons Learned", "Notes", or "Troubleshooting".
   Prefer executable rules over incident reports.

6. Update `memory_module_v1/long_term_memory/MEMORY.md`.
   Record cross-task lessons, user preferences, or system behavior improvements.

7. Avoid duplicate entries.
   If the same lesson already exists, update the existing entry instead of appending a duplicate.

## Writing Rules

### Active Skill Content

Write task-level or workflow-level lessons:

- preferred and fallback approach priority
- common failure signals
- which fallback to switch to when a specific error appears
- which parameters, formats, or APIs are more stable

### Long-Term Memory Content

Write lessons that remain useful across tasks:

- the user wants the agent to learn from failures
- a type of external dependency is unstable in this environment
- a class of approach is more reliable in this project
- a skill was corrected based on a real failure

## Recommended Formats

### Lesson Entry In A Skill

```md
## Lessons Learned

- [YYYY-MM-DD] When `<preferred approach>` produces `<error signal>`, switch to `<fallback approach>` first. Do not repeatedly retry the same path.
```

### Long-Term Memory Entry

```md
## Lessons Learned

### YYYY-MM-DD: <Topic>

- Problem: <stable feature of the first failure>
- Working approach: <fallback that eventually succeeded>
- Next-time note: <what to do first in future>
```

## Tool Suggestions

- Use `read_file` to read the active skill and `memory_module_v1/long_term_memory/MEMORY.md`.
- Use `python_repl` or `terminal` only for controlled file edits.
- If you modify skill frontmatter, refresh the skills snapshot. Body-only changes usually do not need it.

## Do Not

- Do not turn one-off network jitter into a long-term rule.
- Do not write user inputs, secrets, or sensitive details into skills or memory.
- Do not modify multiple unrelated skills at once.
- Do not paste a verbose "what happened this time" log as the lesson.

## Done Criteria

1. The active skill contains a more robust execution rule.
2. `memory_module_v1/long_term_memory/MEMORY.md` contains the matching long-term lesson or user preference.
3. The next agent can avoid the same failure path by reading only the skill and memory.
