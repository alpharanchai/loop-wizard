# compile-the-ranch-daily-digest-and-publi — loop memory (Move 4 of 5)

# MEMORY = state that lives across turns and days, written to disk.
# CONTEXT = the window the agent sees THIS turn, cleared on every refresh.
# A loop bridges today -> tomorrow through MEMORY only. Without this file, every day
# starts from the same square (the Amnesiac Loop).
#
# This file MUST be committed to the repo — otherwise tomorrow's cloud runner can't see it.

| finding | source | priority | status |
|--------------------|--------------|----------|--------|
| (example) first finding | CI #0000 | P0 | open   |

# Why each column matters:
#   no source   -> you can't audit where a finding came from
#   no priority -> you can't order the work
#   no status   -> tomorrow can't pick up the baton
# Extend as needed: last_seen, retry_count, assigned_to
