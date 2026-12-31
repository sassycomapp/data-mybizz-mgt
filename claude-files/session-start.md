---
title: "session-start"
description: Load the full working context before any reply in a new session
argument-hint: [project or topic, e.g. mb-1-fda, mb-3-cs, pdlf]
doc-id: "mb-9b800795"
updated: "2026-12-31"
type: record
aliases: ["mb-9b800795"]
---

# Session start

Topic: $ARGUMENTS

Read only. Write, edit or run nothing that changes anything until David gives the task and approves it.

## Steps

1. Treat `~/.claude/CLAUDE.md` as binding.
2. Search GBrain before opening any file by hand. This step is required, and its results appear in the reply. In a project workspace (`Projects-FDA`, `-CS`, `-Subs`, `-Ecom`, `-Mgmt`) only the Librarian searches: skip this step and step 4, and state under GBrain that the Librarian searches there.
   - Run the GBrain MCP tool `search` on the topic, with `source_id: "__all__"`. Never use `query`.
   - Run `search` again for each exact name in the topic (project slug, document name, feature number), with `source_id: "__all__"`.
   - Note the canonical file each result points to. GBrain is advisory; the file is the source of truth.
3. Read in full, in this order:
   - `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/projects-explainer.md`
   - `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/projects-config.md`
   - `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/projects-reference.md`
   - `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/projects-learnings.md`
   - `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/docmap.md`
   - `/mnt/c/mybizz/mybizz-os-docs/os-reference-docs/mybizz-structure.md`
4. Read the canonical files GBrain pointed to in step 2, and confirm each fact in them.
5. The learnings are standing rules. A document that contradicts a learning is wrong: follow the learning and report the contradiction.
6. Hold these principles:
   - Each project is a separate application with its own design, developed in its own App 1 and deployed as its own App 2. Projects share nothing.
   - A feature shared by two or more projects is designed once in `project-library-global`, as a module, and each project builds its own instance from it (L12). A project's adaptation of a shared feature lives in its own library's `features\{slug}-f-nnn-a\` folder and holds only the difference (L13, `docstd-feature-organisation`).
   - Which project is built or launched first is a business decision. It never makes one project depend on another (L14), and it appears in no development document.
   - One fact, one home. A second copy of a fact drifts; point to the home instead.
7. For a project topic, read that project's `AGENTS.md` and `{slug}-config.md` in `{slug}-project-library`, and the files in its `planned-work` folder. A file that does not exist yet is reported under State.
   In the `Projects-Global` workspace, with or without a topic, also read every file in `C:\dev\project-library-global\planned-work\`. For each, State gives its current position and its next action, as the file states them.
8. For a project topic, read the project's step states from the ledger with this command, written exactly so and run on its own, with no `cd` or other command before it (any other form runs inside the sandbox, where the ledger cannot be reached):
   `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT step_number, status FROM steps WHERE project_slug='<slug>' ORDER BY sort_order"`
   No rows means the project has no PDLF run yet; State says so plainly.
9. Reply in this format only, then wait for the task:
   - **GBrain:** each search run (tool and words) and the canonical files it pointed to, numbered.
   - **Read:** confirm each document above was read, in one line.
   - **State:** where the project stands, from the ledger and the files only (max 5 numbered bullets). State only what is; never repeat a task list's scheduling as the project's state.
   - **Conflicts:** any contradiction found between documents, numbered. Omit if none.
   - **Ready:** when a planned-work file read at step 7 names a next action: "Ready to continue with: <that next action>." Otherwise: "Ready for the task."

A reply without the GBrain part breaks this routine.
