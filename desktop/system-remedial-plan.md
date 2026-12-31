---
title: "system-remedial-plan"
doc-id: "mb-a18546b0"
updated: "2027-01-01"
type: record
tags: ["documents"]
aliases: ["mb-a18546b0"]
---

# System Remedial Plan

**Purpose:** The checklist and devlog of the system-wide remediation. It is the only progress record of this work.

**How to read it:** `[x]` is finished, `[ ]` is not. Each finished item carries a line **Done**, with the date, what was done and the result. Numbers after **F** are the original findings; the list of findings is at the end.

**Goal:** one simple, integrated, efficient and reliable system. Simple, secure, robust, fit for purpose.

## Where it stands

| Stage         | Subject                        | State               |
| ------------- | ------------------------------ | ------------------- |
| Phase 1 and 2 | Workflow designed and approved | Finished            |
| 1             | Safe starting point            | Finished 2026-12-31 |
| 2             | One set of instructions        | Finished 2026-12-31 |
| 3             | Fewer controls                 | Finished 2026-12-31 |
| 4             | Lighter Agency                 | Finished 2026-12-31 |
| 5             | Proof on real work             | Finished 2026-12-31 |
| 6             | The other workspaces           | Finished 2026-12-31 |
| Audit         | Final acceptance audit         | Corrections under way |

**Waiting for David:** saving everything with `commit-all.sh`, and then his word to go on with Step 23 in the new way (item E.3).

## David's rulings for this work (2026-12-31)

1. Claude may start the session in `Projects-Cupcake` that drafts the new rules, for this remediation only. David alone installs the rules.
2. A system fault that does not stop the task waits until the next planned stop. A fault that stops the task or threatens security is corrected at once.
3. Outside a PDLF run, one approval covers a whole named list of files until that work is done. Auto mode stays forbidden.
4. PDLF is project agnostic and builds five applications. A Controller that works in one application may correct PDLF and Mybizz-OS documents, but every correction must be right for all five. It never changes a control program.
5. The Librarian's saved files are searched first, in the project's `pdlf-outputs\{step}\librarian` folders, for every step and every application. The system's own documents are opened only for what those files do not hold.
6. 2027-01-01: one Claude does a whole PDLF step; a step is not broken into tasks. The Controller, the Orchestrator and its subagents go. The Librarian, GBrain, Cupcake, the QC and the lock stay. Claude and the QC look only in the step's own `librarian` folder and ask the Librarian for what is missing; the Librarian looks first in the folders of the earlier steps. The QC checks only whether the work is what was specified, and it alone locks the step.

## Rules that hold in every stage

- No new system, layer or standing document is added. The number of controls must fall.
- A cause is corrected, not a symptom. What works is kept.
- One session works at a time. Only Stage 5 uses agents.
- Removals are listed in plain words, and David is asked separately.
- A file that is not named here is changed only after David's yes.
- A stage starts only when the stage before it is complete.
- A test that fails twice stops the work, and David is told.
- The paused sessions of Projects-FDA and Projects-Global stay untouched.

---

## Phase 1 and 2: Design and approval

- [x] **P.1** Establish which files, rules, settings and programs each finding touches.
  - **Done** 2026-12-31: by reading only. The Agency's own table in `spec-execution-discipline` already says who does what in every PDLF step, so the step documents need few corrections.
- [x] **P.2** Design the workflow and present it to David.
  - **Done** 2026-12-31: six stages and a final audit, covering all 34 findings.
- [x] **P.3** David approves the workflow.
  - **Done** 2026-12-31: approved, with rulings 1 to 5 above.
- [x] **P.4** Record the workflow in this file.
  - **Done** 2026-12-31: this file.

---

## Stage 1: Safe starting point

**Session:** Claude's present session, because it already holds the figures. **Expected result:** a saved state to return to, and figures to compare with.

- [x] **1.1** Check that every changed file can be saved without a refusal.
  - **Done** 2026-12-31: a trial run on the five repositories with changes. It found one obstacle: `master-task-list.md` was deleted while an old session page still links to it. That list held only the word "Closed", so the save command now confirms the deletion. The trial then passed.
- [x] **1.2** Save every repository with `commit-all.sh`. **(David)**
  - **Done** 2026-12-31, 11:52: David ran the command. Checked afterwards: the six repositories that changed hold nothing unsaved and are level with GitHub. The state to return to is named "Before the system remediation: the state of 2026-12-31".
- [x] **1.3** Record the starting figures: reading, agents, time, refusals, controls. (F1, F19)
  - **Done** 2026-12-31: written in the table at the end of this stage. Stage 5 and the final audit compare with it.
- [x] **1.4** Look once for session records of the OpenCode period of MB-3-CS. (F33)
  - **Done** 2026-12-31: the records exist, in OpenCode's own database, and were read without changing them. Finding 33 is settled.
  - **Confirmed:** 12 sessions between 29 October and 25 November took the application from Step 1 to Step 22, on a light GLM model. No sub-agent was used.
  - **Confirmed:** the cost came from reading. The sessions opened 9.5 million characters, and the model went over its own history for about 870 million tokens.
  - **Different from David's account:** 52 questions were put to David. About half were technical, such as a syntax error or a program that did not start.
- [x] **1.5** Confirm that David's rulings are saved in Claude's memory. (F34)
  - **Done** 2026-12-31: checked on the disk. `agent-use-mandates.md` and `who-searches-reads-decides.md` were saved at 09:45, and the memory index names both.
- [x] **1.6** Start a temporary count of permission cards. Stage 6 removes the count. (F31) **(David installs)**
  - **Ready:** built in `C:\temp\card-count` and tested on a copy of the settings. It adds one line per card to a list, decides nothing, and can be taken out completely. The command of 1.2 turns it on.
  - **Done** 2026-12-31, 11:53: turned on by David's command. It recorded its first card one minute later.

**Complete when:** every repository is saved, the figures are written below, and the card count records a card.

### Starting figures

| Subject                                                | Figure on 2026-12-31                          | Source                                                             |
| ------------------------------------------------------ | --------------------------------------------- | ------------------------------------------------------------------ |
| Step 23, tasks closed since 28 December                | 0 of 8                                        | Ledger record in the FDA devlog                                    |
| Reading for task 1 on 30 December (13 screens)         | 6.46 million characters, 8 agents, all Sonnet | Agents' own session records                                        |
| Share of that reading spent on the Agency's own papers | About 35%; the review itself about 20%        | The same, sorted roughly                                           |
| Times the extract was opened                           | 50, by 8 agents                               | The same                                                           |
| Agents that lost their memory in that task             | 5: both workers twice, three QCs once         | The same                                                           |
| Time for that task, not finished                       | About 2 hours 55 minutes                      | The same                                                           |
| Allowance used, with Claude's own work beside it       | About 97% of one 5-hour limit, 14% of a week  | Claude's usage display                                             |
| Refusals by the controls in the recorded sessions      | 55                                            | Session records                                                    |
| Commands run outside the sandbox                       | At least 216, in six sessions                 | Session records                                                    |
| Messages from David that only confirmed something      | At least 63 of 479                            | Session records                                                    |
| Cupcake rules, and their tests                         | 30 rules, 373 tests                           | The folder of the rules                                            |
| Controls that can refuse work                          | 5                                             | Settings, sandbox, second protection program, Cupcake, ledger lock |
| Stored one-time permission clicks                      | 26 in Projects-FDA, 99 in Projects-Global     | The settings files                                                 |
| Permission cards shown                                 | Not recorded until item 1.6                   | None                                                               |

---

## Stage 2: One set of instructions

**Session:** Sonnet, medium. **Expected result:** each subject has one rule, and the old wording is gone.

- [x] **2.1** Write the one rule for each subject, before any file is changed: searching, reading, approval, agents and models, saving, faults during a task, messages between sessions. (F9)
  - **Done** 2026-12-31: ten rules, R1 to R10, each with one home. They are in the table at the end of this stage, and every correction below follows them.
- [x] **2.2** Correct `CLAUDE.md`: searching, approval of a named list, agents, faults that wait, and only intent goes to David. (F11, F13, F14, F22)
  - **Done** 2026-12-31: the draft is ready in `C:\temp\remediation\stage-2`. Seven lines are corrected and three are added, all from David's rulings; everything else is word for word as it was. Item 2.4 puts the draft in place.
- [x] **2.3** Correct the five project `AGENTS.md` files: the Librarian searches, and its saved files come first. (F11)
  - **Done** 2026-12-31: five drafts are in `C:\temp\remediation\stage-2\`, with rules 4, 5 and 6 rewritten in the same words in all five (R1, R3, R4, R7). Nothing else in them differs from the files in place.
- [x] **2.4** Put the six files of 2.2 and 2.3 in place. **(David, one command)**
  - **Done** 2026-12-31, 12:26: David ran the command. Checked afterwards: all six files are the same as their drafts. Copies of the files as they were are in `C:\temp\remediation\stage-2\before`.
- [x] **2.5** Correct `projects-reference` and the two session checklists: agents, searching and saving. (F9, F11, F14)
  - **Done** 2026-12-31: `projects-reference` now states who searches, where a workspace may write, who saves and how a step is run by the four agents. Points 3, 6, 7 and 8 of both checklists follow R4, R5 and R6, and no longer name the `mg-grant` command, which Claude Code replaces.
- [x] **2.6** Correct `pdlf-build-plan` and `pol-memory-and-knowledge`: approval, saving and searching. (F9, F13)
  - **Done** 2026-12-31: the build plan now gives the run its permission up to the next planned stop, names the Orchestrator as the saver, the Librarian as the searcher and the home of the run's rules, and no longer puts each step in its own session. The memory policy gives searching to the Librarian and follows R8 and R9 for corrections.
- [x] **2.7** Correct `a01-config`, `c20-config`, `c22-config`, `c23-config` and `spec-execution-discipline`: reading, and the model of the QC. (F12, F26)
  - **Done** 2026-12-31: the QC now runs on the Light model unless the task map marks Main; the theme documents are read by the Librarian; and `spec-execution-discipline` states who searches and reads, which faults wait, and who corrects a document (R1, R3, R8, R9).
- [x] **2.8** State in `spec-execution-discipline` that a correction to PDLF must be right for all five applications, and that project facts stay in the project's library. (Ruling 4)
  - **Done** 2026-12-31: stated in the section "Writing Outside the Project's Folder" (R9).
- [x] **2.9** State that text from another session is Claude's text, never David's ruling. (F24)
  - **Done** 2026-12-31: R10 is stated in `spec-execution-discipline`, after the table "Who Does What a Step Names". The coordinating session writes it in `CLAUDE.md`.
- [x] **2.10** Correct the Mybizz-OS documents that present OpenCode as the present system: `mybizz-os-explainer`, `skills-catalog`, `daily-ops`, `opencode-reset-management`, `system-integrity-explainer`, `system-integrity-operating-guide`, `memory-master-explainer`, `repo-organization`, `wsl-path-references`, `morning-tasks-explainer`. (F27)
  - **Done** 2026-12-31: the documents now name Claude Code as the harness and keep OpenCode only for OpenCode's own use. `opencode-reset-management` and `system-integrity-explainer` needed no change.
- [x] **2.11** Do the same in the Cupcake, GStack, Graphify and GBrain documents, and correct the outdated state in `mb-1-fda-config`. (F27)
  - **Done** 2026-12-31: the GStack, GBrain and Graphify explainers and references now name Claude Code where they spoke of OpenCode alone; the Cupcake documents already named both. `mb-1-fda-config` states Step 22 closed and Step 23 under way, as the ledger shows.
- [x] **2.12** List old working papers that still give instructions, for David's decision on removal. (F9)
  - **Done** 2026-12-31: listed below.
  - **Removed** 2026-12-31, with David's yes: `rebuild-pdlf.md`, `rebuild-pdlf-findings.md`, `build-sheets\`, `build-notes\`, `ledger-new-steps.sh` and `.sql`, `fewer-cards.py` and `mb-close-out-copy.md`. Git keeps them. The others stay, because live documents point to them or their work may not be finished.

| Paper | Old instruction a search would find | Work finished? How known |
|---|---|---|
| `C:\pdlf\pdlf-library\planned-work\rebuild-pdlf.md` | Every recommendation approved, no go-ahead awaited; no subagents | Yes. Its "Where we are" says P1 to P8 and B1 to B29 are done |
| `C:\pdlf\pdlf-library\wip\build-sheets\` (B1 to B29) | Work sheets for sessions that work alone | Yes. A record stands for each sheet, and the plan above says all are done |
| `C:\pdlf\pdlf-library\wip\build-notes\` (B1 to B29) | Records, with no standing instruction | Yes, as above |
| `C:\pdlf\pdlf-library\wip\rebuild-pdlf-findings.md` | Fixes "approved", with old line numbers | Yes. The proof session B28 is marked done |
| `C:\pdlf\pdlf-library\wip\for-david.md` | Part 9 point 5: a project session writes only in its own folder | Parts 1 to 7 are marked done. Parts 8 and 9 are for later runs; whether David still wants them is not known |
| `C:\pdlf\pdlf-library\wip\ledger-new-steps.sh` and `.sql` | "Run once by David" | Yes. The ledger's rule for findings already lists the new steps |
| `C:\pdlf\pdlf-library\wip\new-gate-password.sh` | Sets a new gate password | Its job in `for-david.md` part 6 is done. It could serve again if the password is lost |
| `C:\dev\project-library-global\planned-work\scoping-operation.md` | Point 4: search GBrain with `query` (against R2) | Yes. Stages 0 to 5 are done, and Mybizz-FDA has since entered PDLF |
| `C:\dev\project-library-global\planned-work\readiness-audit\` | Briefs and programs telling reader agents to read whole folders | Yes. `audit-state.md` says the audit is complete |
| `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\wip\fewer-cards.py` | "Run once by David" | Yes. Claude Code's settings hold its entries |
| `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\wip\context-migration-map.md` | One file move | Yes. The file is at its new place |
| `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\wip\handover-claude-into-mybizz-os.md` | A discussion to be continued | Not confirmed |
| `C:\mybizz\mybizz-os-docs\os-reference-docs\mb-close-out-copy.md` | An old copy of the close-out skill, with OpenCode's grant command | Yes. The skill itself is `C:\mybizz\mb-close-out\mb-close-out.md` |

Taken off the list 2026-12-31: `rules-cupcake-global-old\`. It holds the source texts of OpenCode's rules, which are still in force.

Live task files that were seen and left off the list: the other files of the `planned-work` folders, and `project-library-global\planned-work\Workflow.md`.
- [x] **2.13** Test: search every current document for the old wording. Test: the document check accepts every changed file.
  - **First run** 2026-12-31: the search was run, the named files agree with R1 to R10, and the document check ran on the five changed repositories with no fault in the changed files (links written as `[[name]]` are converted at the next commit; the five installed `AGENTS.md` wait for item 2.4).
  - **Checked by the coordinating session** 2026-12-31: every changed line was read against R1 to R10. Three points were settled: how David's answer counts when the Controller passes it on (R10), when a finished file may be removed, and one mention of the deleted task list.
  - **Done** 2026-12-31: twelve files that the plan does not name are corrected, with David's yes. Searching: `docstd-feature-scoping`, `scoping-operation`, the command `session-start`, `chk-pdlf-self-test`. Approval and saving: `pdlf-skills-scoping-strategy`, `mb-3-cs-explainer`, `pol-development` of `mb-3-cs`. OpenCode's grant command: `mb-close-out-reference`, `project-docs-config`, `project-docs-reference`, `grant-paths`. OpenCode named in a pop-up: `morning-tasks.ps1`. The skill `mb-catalogue` is corrected in Stage 4.
  - **Second run** 2026-12-31: the search was repeated in all system documents and the six libraries. The document check ran on all seven repositories that hold changed files, with no fault in a changed file.
  - **Done** 2026-12-31: the last line, `software-requirements-specification.md:78` of `mb-3-cs`, is corrected with David's yes. The search finds no such line in the five libraries. Stage 2 is complete.

**Complete when:** the search finds no two current instructions that disagree on the subjects of 2.1.

### The one rule for each subject

| No. | Subject                          | The one rule                                                                                                                                                                                                                                              | Its home                    |
| --- | -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------- |
| R1  | Searching in a project workspace | Only the Librarian searches. The Librarian looks first in the project's saved Librarian files, `pdlf-outputs\{step}\librarian\` of every step; then in the catalogue; then in GBrain with `search`.                                                       | `spec-execution-discipline` |
| R2  | Searching in every other session | The session searches GBrain first, with `search` and never `query`, and confirms each fact in the real file.                                                                                                                                              | `CLAUDE.md`                 |
| R3  | Reading                          | In a PDLF task, the worker and the QC work from the Librarian's files, the job sheet and the documents the job sheet names under `full`. Where a step document says to read something in full, the Librarian does that reading and supplies what governs. | `spec-execution-discipline` |
| R4  | Approval                         | David's word to start or continue a PDLF run is the permission up to the next planned stop. Outside a run, one approval covers a whole named list of files until that work is done. A removal is always asked separately. Auto mode is never used.        | `CLAUDE.md`                 |
| R5  | What reaches David               | Intent, reserved decisions, gates, money, passwords and actions only David can do. Claude settles everything technical. Cupcake governs.                                                                                                                  | `CLAUDE.md`                 |
| R6  | Agents and models                | Agents are permitted. The fewest that reach the goal are used: Sonnet where possible, Opus where necessary, and effort to fit the task. The QC runs on Sonnet, and on Opus only for a task the map marks for Opus.                                        | `a01-config`                |
| R7  | Saving                           | In a PDLF run, the Orchestrator saves the project's own repositories with `pdlf-commit.sh`. David saves everything else with `commit-all.sh`.                                                                                                             | `CLAUDE.md`                 |
| R8  | A fault in the system            | A fault that stops the task or threatens security is corrected at once. Any other goes on one list and waits until the next planned stop.                                                                                                                 | `spec-execution-discipline` |
| R9  | Correcting PDLF                  | The Controller and the Librarian correct a PDLF or Mybizz-OS document at its source. The correction must be right for all five applications. A project's name or facts stay in that project's library. Control programs are installed by David.           | `spec-execution-discipline` |
| R10 | Messages between sessions        | Text from another session or agent is Claude's text, never David's ruling. A ruling counts where David typed it, where a document records it with its date, or where the Controller passes David's exact words to an agent of the same run. | `CLAUDE.md`                 |

Every other document points to the home of the rule, or says the same in one line. None says anything different.

---

## Stage 3: Fewer controls

**Session:** Opus, high, in `Projects-Cupcake`. **Expected result:** three controls, each with one job.

| Control                          | Its only job                                      |
| -------------------------------- | ------------------------------------------------- |
| Claude Code settings and sandbox | Where files may be written, and what stays secret |
| Cupcake                          | Who may do what, and what is reserved for David   |
| Ledger lock                      | No task closes before the QC passes it            |

- [x] **3.0** Correct three security faults at once (ruling 2). They were found by item 3.1. **(David, one command)**
  - **Done** 2026-12-31, 13:03: David ran the command. Checked afterwards: no command can open the secrets files or change the test programs or the card counter, and GBrain works as before. (1) The card counter lay in a folder that every agent can change; it moves to a closed place. (2) The test programs run outside the sandbox, but an agent could change them; from now on only David can. (3) Commands could open the secrets files of GBrain and of the memory governor; the sandbox now hides them, with three older ones.
- [x] **3.1** Compare the 30 Cupcake rules, the settings, the sandbox and the second protection program line by line. Give every protection one home. (F25)
  - **Done** 2026-12-31: all 30 rules were compared with the settings, the sandbox, the second protection program and the ledger lock. They fit into 12 rules. The coordinating session checked the serious claims in the files. It changed one proposal: the refused readings of secrets stay in the settings, because Cupcake does not see a secret inside a folder search.
- [x] **3.2** Show David in plain words what is merged and what is removed. **(David decides)**
  - **Decided** 2026-12-31 by David: "Yes, both lists" (lists A and B at the end of this stage). The Stage 3 session drafts the rules and the gate; the coordinating session drafts the settings and the installation.
- [x] **3.3** Merge the 30 rules into about 12, with their tests. (F25)
  - **Done** 2026-12-31: 12 rules are drafted. All 373 old tests are kept with the same expected answers, and 153 new ones were added. The coordinating session judged all 526 again with a program of its own: none is wrong. The drafts come into force with 3.12.
- [x] **3.4** Replace the limit of 5 agents per session with 8 per task. Allow Opus where the approved task map names it. (F14, F15, F18)
  - **Done** 2026-12-31: drafted and tested. The count starts anew when a task is closed. Agents started at the same moment are counted too. The question that the gate puts to the ledger was tried on the real ledger and gives the right task. No task map names a model yet; that is item 4.8.
- [x] **3.5** Allow the Controller and the Librarian to correct PDLF and Mybizz-OS documents from a project workspace. Control programs stay closed. (F23)
  - **Done** 2026-12-31: drafted and tested. Control programs stay closed, for commands as well.
- [x] **3.6** Refuse a project's name or facts in a PDLF document that is corrected from a project workspace, so that PDLF stays right for all five applications. (Ruling 4)
  - **Done** 2026-12-31: drafted and tested. A project's name is refused. A fact without a name cannot be recognised by a program; the Controller and the QC watch for it.
- [x] **3.7** Remove `protected-files-hook.sh`, after 3.2, because Cupcake holds the same rule. (F25)
  - **Done** 2026-12-31: removed by the installation of 3.12. Cupcake refuses the same writes.
  - **Ready** 2026-12-31: the program's entry leaves the settings in the installation of 3.12.
- [x] **3.8** Find what still causes permission cards. Replace the 125 stored one-time clicks with one short list. (F20, F29)
  - **Done** 2026-12-31: the smaller settings are in force. In the first half hour after it, the card counter recorded two cards, both for exceptional actions of the coordinating session (reading David's terminal, one look outside the sandbox).
  - **First evidence** 2026-12-31: the card count recorded four cards in its first minutes, all for reading commands of Claude that were written in a complicated form (loops, or one command inside another). Simple commands caused none. Sessions of this remediation are told to write simple commands.
  - **Ready** 2026-12-31: the smaller settings are drafted and tested on copies of all seven settings files. 59 refusals and 2 cards leave the shared settings, 8 refusals leave each project workspace, and all stored clicks go. A second run stops without a change.
- [x] **3.9** Settle which programs may run outside the sandbox. Everything else stays inside. (F3)
  - **Done** 2026-12-31: in force since the installation of 3.12.
  - **Ready** 2026-12-31: settled in list A, item 5. Each project workspace also gets one sandbox line that closes its own App 2 to every running program.
- [x] **3.10** Test that a progress list written by `pdlf-task.py` is accepted when it is saved. (F28)
  - **Done** 2026-12-31: four forms of the list, made on a copy, passed the document check and the scan for secrets; a deliberate fault was refused. The real program `pdlf-task.py` was not run for this; Stage 5 shows it in practice.
- [x] **3.11** Test every rule both ways: forbidden actions are refused, normal agent work passes.
  - **Done** 2026-12-31: the real Cupcake judged 526 tests during the installation: 332 refusals and 194 permitted actions, none wrong.
- [x] **3.12** Install the new controls. **(David, one command)**
  - **Done** 2026-12-31: David ran the installation. All in place. What is installed is identical to what was tested.
  - **Tested** 2026-12-31 on copies: a full installation, a failed rule test, a failed settings change and a window closed halfway. After each failure every file was exactly as before.
  - **Prepared** 2026-12-31: one installation for the rules, the gate and the settings. It keeps a copy of everything first, changes the settings only when every rule test passes, and puts everything back after a failure. It stops while a draft is missing or has changed since it was checked.
- [x] **3.13** Repeat the tests on the installed controls, and bring `cupcake-config` and `cupcake-reference` level with them.
  - **Tried live** 2026-12-31: a commit and a new file among the test programs were refused, each with its own message. Normal reading and editing passed.
  - **Under load** 2026-12-31: 17 actions sent at once all got an answer; the last came about 45 seconds after the first. One action alone costs 2.0 seconds. Before, 12 of about 40 were refused for want of an answer.
  - **Cause of the slowness found** 2026-12-31: every open Claude session keeps its own `gbrain serve` program running, and each uses about a tenth of a processor while idle. Nine were running: one of the four processors and about 1 GB of memory. Finished sessions are therefore archived, and before Stage 5 as well. After three were archived, the idle computer was about 18% busy instead of about 42%.
  - **Documents level** 2026-12-31: `agency-config`, `cupcake-config`, `cupcake-reference`.
  - **Decided** 2026-12-31 by David: `agent-limits.sh` and `agent-limits.json` are deleted, with the installation of 4.12. Four documents that the plan did not name are corrected. Three finished sessions are archived.
  - **Done** 2026-12-31: `claude-code-config`, `claude-code-learnings`, `projects-config` and `mb-compile-rules-learnings` are level too. Stage 3 is complete. Not seen yet: the new rules in a real run of a project workspace; Stages 4 and 5 show that.

### List A: what changes

1. The 30 Cupcake rules become 12. Every refusal stays, with its own message.
2. A task may use up to 8 agents, instead of 5 in a session. Opus is allowed only for a task whose approved map names Opus.
3. The Controller and the Librarian may correct documents (`.md`) of PDLF and Mybizz-OS from a project workspace. Every other agent and every control program stays refused.
4. A correction from a project workspace that puts one project's name into a PDLF or Mybizz-OS document is refused. A fact without a name cannot be recognised by a rule; the QC and the Controller watch for that.
5. Agents may run five programs outside the sandbox: `pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-task.py`, `ts_local.sh` and `gbrain`. Docker and the release scanners need David's card. Everything else stays inside.
6. David's own signed-in browser is closed to agents. They use the separate test browser. No PDLF step names David's browser.
7. Three gaps are closed: secrets found through a folder search, database deletion through Docker, and GBrain's writing commands `capture` and `sources`.
8. The gate must keep answering when several agents work at once. In a trial, 12 of about 40 simultaneous questions got no answer in time and were refused.

### List B: what is removed

1. The second protection program, `protected-files-hook.sh`. Cupcake refuses the same writes, and more.
2. 60 lines in Claude Code's shared settings that Cupcake or the sandbox already covers.
3. 8 lines in the settings of each project workspace that Cupcake and the sandbox already cover. Two of them are what stops item 3 of list A.
4. The 125 stored one-time clicks. Seven lasting permissions replace them: files in `C:\temp`, three reading tools of GBrain and three skills.

### The 12 rules

| No. | Rule | Its one subject | Takes in |
|---|---|---|---|
| 1 | `cup-agent-starts` | Who starts and messages whom, how many, on which model | agency-lines-of-command, agent-limits |
| 2 | `cup-agent-duties` | What each agent may write, record and use | agent-skills, controller, librarian, orchestrator, qc and subagent limits, the maps |
| 3 | `cup-knowledge-through-the-librarian` | Who searches and opens documents | documents-closed, knowledge-through-the-librarian |
| 4 | `cup-project-write-boundary` | What a project workspace may write outside its project | project-write-boundary, items 3 and 4 of list A |
| 5 | `cup-protect-controls` | Controls, rules and instruction files are David's | protect-governance-controls, protect-instruction-files, rules-one-party, the check programs |
| 6 | `cup-protected-places` | App 2, dependencies, build files and third-party copies | anvil-yaml-dependencies, protect-release-path, protected-places |
| 7 | `cup-developer-only-acts` | Approving, saving, publishing and installing | developer-only-approvals, no-direct-commit-or-publish, no-installs-or-upgrades |
| 8 | `cup-no-destruction` | Nothing that cannot be undone | no-destructive-database-commands, no-history-destruction, deletion of a repository |
| 9 | `cup-no-test-tampering` | Tests and check settings stay honest | no-test-tampering, no-check-tampering |
| 10 | `cup-governed-memory-only` | How knowledge and document stamps are written | governed-memory-only, the stamps |
| 11 | `cup-no-secret-access` | Secrets | no-secret-access |
| 12 | `cup-no-escape` | Leaving the permissions, the sandbox or the network limits | no-escape-from-permissions, windows-programs, outbound-network-allowlist, the browser |

**Files:** the Cupcake rules and tests, `cupcake-gate.py`, `protected-files-hook.sh`, `agent-limits.sh`, `agent-limits.json`, Claude Code's shared settings and the settings of the workspaces.

**Complete when:** every forbidden action is refused, every normal action passes, and routine work causes no permission card.

---

## Stage 4: Lighter Agency

**Session:** Sonnet, high. **Expected result:** each agent receives what it needs once, in small files.

- [x] **4.1** Make the Librarian search the saved files of all steps of the project first, and the system's documents only for what is missing. A saved passage is used only while its source is unchanged. (F1, F7, F16, F21, ruling 5)
  - **Done** 2026-12-31: `mb-extract` and the Librarian draft now take saved passages first, and `extract.py` marks each as standing or changed. Tested on copies: a saved question was served, and a changed source made its passage invalid.
- [x] **4.2** Make every agent look in the Librarian's folder of its step before it asks the Librarian. (F7, F21, ruling 5)
  - **Done** 2026-12-31: written into the skills and agent drafts that ask the Librarian. Not yet tried with agents.
- [x] **4.3** Have the Librarian supply small files by subject. Each item of a task names only the files it needs. (F6, F16)
  - **Done** 2026-12-31: one file for each subject, at most 30,000 characters each, and each item names its own files. The refusal of a larger file was tested on the drafts.
- [x] **4.4** Put the acceptance criteria in the job sheet, and end the separate criteria document and its agent start. (F17, F30)
  - **Done** 2026-12-31: the Orchestrator writes the criteria into the job sheet, and the QC judges their coverage first. The lock tests passed on a test database: no task closes without the QC's pass.
- [x] **4.5** Remove any other paper of a task that nobody uses. (F30)
  - **Done** 2026-12-31: removed from the procedure: the criteria document, the passage list of each item, the `difficulty` key and the catalogue start after each task. No file was deleted.
- [x] **4.6** Set the size of a task so that one agent finishes it without losing its memory. (F8)
  - **Done** 2026-12-31: a task states a size of at most 300,000 characters and may open at most 150,000; the draft programs refuse more. Whether that is small enough is for Stage 5 to prove.
- [x] **4.7** Limit the second inspection to the corrections and what they touch. (F8, F21)
  - **Done** 2026-12-31: the check names the changed lines, and the pass counts what earlier inspections of the task had already read. Tested on a test database.
- [x] **4.8** Name the model and effort of every agent in the task map: Sonnet where possible, Opus where necessary. (F18)
  - **Done** 2026-12-31: the map must name `model`, `effort` and `size` for every task, and a task has at most 8 agents. The count of 5 agents and `agent-limits.sh` are gone from `mb-run-monitor`.
- [x] **4.9** Make the Controller report a stopped agent within 10 minutes, with the existing `mb-run-monitor` and `agency-watch.py`. (F5)
  - **Done** 2026-12-31: the Controller looks every 5 minutes. `agency-watch.py`, unchanged, showed a made-up silent agent.
- [x] **4.10** Apply ruling 2 in `mb-fault-correction`: a fault that does not stop the task goes on one list for the planned stop. (F4, F10)
  - **Done** 2026-12-31: such a fault goes on `planned-work/system-faults.md` of the project library and is corrected before the next planned stop.
- [x] **4.11** Limit what reaches David to intent, reserved decisions and gates. (F20, F22)
  - **Done** 2026-12-31: written in `mb-developer-report` and the Controller draft; money, passwords and actions only David can do also reach David.
- **Checked** 2026-12-31 at the source: 12 tests of the checking programs, 42 tests of the ledger lock on a throwaway database, and 50 judgements of the new actions by the rules in force. None is wrong.
- **Decided** 2026-12-31 by David: the unused skill `mb-acceptance-criteria` is deleted with the installation. The lines about the criteria in `agency-scope`, `orchestrator-scope`, `qc-scope`, `skills-local-readme` and `skills-catalog` are corrected.
- **Prepared** 2026-12-31: the three rule texts that named the deleted files are redrafted (519 tests, none wrong), and the installation was tried on copies. After each of four made-up failures nothing was left changed.
- [x] **4.12** Install the changed agents, skills and programs. **(David, one command)**
  - **Done** 2026-12-31: David ran the installation. Every installed file is identical to the tested one. All 519 rule tests passed in the real Cupcake. The two limit files and the skill `mb-acceptance-criteria` are gone.
  - **Goes with it:** `agent-limits.sh` and `agent-limits.json` are deleted, and Cupcake's rules stop naming them.
- [x] **4.13** Test: the existing program tests pass. Test: a question already answered is served from the saved files. Test: a deliberately stopped agent is reported.
  - **Done** 2026-12-31: 12 tests of the installed programs pass, with the saved answer and the changed source among them. The 42 lock and tool tests passed on the same files before the installation. 50 new actions are judged rightly by the installed rules. A stopped agent in a made-up record is shown by `agency-watch.py` with its silent minutes; a live one is watched in Stage 5.
  - **To settle there too:** `mb-submit-memory` signs in to the memory governor with a command that only works outside the sandbox, where the Librarian may not go.

**Files:** the four agent definitions, the Agency's skills, `agency-reference`, `agency-config`, `agency-plan`, `agency-devlog`, `check-task.py`, `extract.py`, `pdlf-task.py`, `agency-watch.py`.

**Complete when:** all tests of 4.13 pass.

---

## Stage 5: Proof on real work

**Session:** Projects-FDA, Controller on Opus, high; at most 8 agents, all on Sonnet. **Limit:** 60 minutes.

- [x] **5.1** Divide task 1 of Step 23 into three smaller tasks.
  - **Done** 2026-12-31: the Controller divided it itself. The map holds 10 tasks; old task 1 is now tasks 1, 2 and 3.
- [x] **5.2** Carry out the first one: the frame, f-010, f-006 and `DESIGN.md`. (F32)
  - **Done** 2026-12-31: closed in the ledger at 17:57 in the repeat, and saved as commit `a6449e2`.
- [x] **5.3** Measure the result against the table below. (F1, F2, F19)
  - **Done** 2026-12-31: every measure is met except the reading. See the repeat below.
- [x] **5.4** Check independently whether the QC missed anything. (F6)
  - **Done** 2026-12-31: nothing missed was found. All 59 findings have their line in the task list with the right priority, and none refers to a finding that does not exist. The 57 forms agree with the requirement index. A sample was held against the real files: the theme's code, the access matrix, UI Standards and the specification of f-003. Every claim in the sample is true. Not every finding was checked at its source, and nothing was seen on a running screen.
- [x] **5.5** Correct the cause of any failure, and repeat the proof once if needed.
  - **Done** 2026-12-31: the causes were corrected and the proof repeated once. David accepted the result with the words "Yes, accept it": the reading limit of a task is 1.5 million characters instead of 1 million.

| Measure                        | Must be                                    |
| ------------------------------ | ------------------------------------------ |
| Task                           | Closed in the ledger, with no open finding |
| Reading by all agents together | Under 1.5 million characters (David, 5.5)  |
| Memory lost by an agent        | Never                                      |
| Closed document opened         | Never                                      |
| Technical questions to David   | None                                       |
| Routine permission cards       | None                                       |

**First proof, 2026-12-31, 16:19 to 16:51. Not passed.**

| Measure | 30 December | First proof | Met |
| --- | --- | --- | --- |
| Task | Not closed after 2 h 55 min | Not closed after 32 min | No |
| Reading, each result counted once | 6,458,174 characters | 1,339,382 characters, 79% less | No |
| Memory lost | 7 times in 5 agents | Never | Yes |
| Closed document opened | - | Never by the worker or the QC | Yes |
| Technical questions to David | - | None | Yes |
| Routine permission cards | - | 5 | No |

- **Why it stopped:** during the inspection a Librarian added two links to `c23-config`. The worker had read that document before, and the evidence check then took it for not fully opened. The Controller stopped as told, and went round nothing.
- **Why it read too much:** the Orchestrator opened two programs to learn their forms, the QC started three Librarians, and the check printed its whole list of questions at every run.

**Corrections made for the repeat (item 5.5):**

- A link added to a document no longer sends finished work back. A changed rule still does.
- Nobody changes a document of an open task for a missing link. The cause is written in the verdict, and corrected when the task is closed.
- The QC asks the Librarian once in an inspection, with everything in one request. The QC opens no map and no earlier verdict.
- The evidence check prints its questions to the QC only, and only when nothing else is wrong.
- The Orchestrator opens no program and no papers of an earlier task to prepare a job sheet.
- The Librarian supplies the properties of the components and the rules for names with every task on screens.
- The agents are told which forms of command bring up a permission card.
- The watch program counted some results twice. It now counts each once.
- **Tested** 2026-12-31: 15 program tests and all 42 lock and tool tests pass on the drafts. The installation was tried on copies: a good one changes the 18 intended files, and a failed one changes nothing.
- **In place** 2026-12-31: David ran the installation. Every installed file is identical to the tested one, and the 15 program tests passed.
- **Repeat started** 2026-12-31, 17:19: a new session in Projects-FDA, with the same limits.

**Repeat, 2026-12-31, 17:22 to 18:00. The task is closed. One measure is not met.**

| Measure | Result | Met |
| --- | --- | --- |
| Task | Closed after 35 minutes, no open finding | Yes |
| Reading | 1,476,763 characters | No |
| Memory lost | Never | Yes |
| Closed document opened | Never; one attempt was refused | Yes |
| Technical questions to David | None | Yes |
| Routine permission cards | None | Yes |

- **Inspections:** two. The first gave three findings, the second none. The inspections took 20 of the 38 minutes.
- **Why the reading is high:** the worker and the QC must each read the rules and the whole work, about 225,000 characters. Old verdicts, the source of a program and rules searched twice came on top.
- **A fault found:** the release refuses a verdict whose questions are copied exactly as `mb-task-release` asks, with the word `LOOK`. The QC had to write the verdict twice.
- **Speed of a whole step:** the tasks run one after another. Nine tasks are left in Step 23, and the map gives each up to 60 minutes.

**Complete when:** every measure is met.

---

## Stage 6: The other workspaces

**Session:** Sonnet, medium. **Expected result:** the same behaviour in all five applications.

- [x] **6.1** Apply the same settings to CS, Ecom, Subs and Mgmt.
  - **Found** 2026-12-31: Stage 3 had already given all five the same settings. Only FDA differs, by two stored clicks from the first proof. The installation takes them out.
  - **Done** 2026-12-31: the two stored clicks of FDA are out. The settings of all five workspaces are now equal, read from the files after the installation.
- [x] **6.1a** Put the corrections in place that David accepted with Stage 5: up to three tasks side by side, each with its 8 agents; no old verdict in a job sheet; the release accepts the word `LOOK`; reading limit 1.5 million characters.
  - **Tested** 2026-12-31: 23 program tests, 42 lock and tool tests and all 519 rule tests pass on the drafts. The installation was tried on copies: a good one changes the intended files, and a failed one changes nothing. Tasks side by side have not yet been tried with real agents; the next run of Step 23 is the first.
  - **Done** 2026-12-31: installed by David. Every installed program and all 17 PDLF skills are identical to the tested drafts; the 23 program tests pass on the installed files.
- [x] **6.2** Run the same tests in all five workspaces.
  - **Before the installation** 2026-12-31: the same 30 actions were judged in each of the five, 150 in all, with the changed gate. None was judged wrongly. The test is repeated after the installation.
  - **Done** 2026-12-31: repeated after the installation with the gate and rules in force. The same 30 actions in each of the five, 150 in all; none was judged wrongly. The actions were judged, not carried out; only FDA has been proved with real agents. Cupcake itself also judged 24 of 24 actions rightly, one allowed and one refused for each rule.
- [x] **6.3** Remove the temporary card count and record its result. (F31)
  - **Result** 2026-12-31: the first proof brought five cards, the repeat none. The installation takes the count out.
  - **Done** 2026-12-31: the count is out of the settings, and its program and log are deleted.
- [x] **6.4** Bring the maps and the catalogue level with the changed documents.
  - **Found in Stage 4:** the two map programs cannot write from a project workspace, because the sandbox closes their folder. The skill descriptions in `skills-catalog` must follow the changed skills.
  - **Done so far** 2026-12-31: both maps and the skill descriptions are level. With David's yes, `commit-all.sh` brings the two maps up to date from now on; the installation puts that in place.
  - **Done** 2026-12-31: the maps, the skill descriptions and the save program are all level.
- [x] **6.5** Save every repository with `commit-all.sh`. **(David)**
  - **Done** 2026-12-31: David ran it, and it ended with "All done." Claude checked the 11 repositories that had changes: each holds today's commit, and nothing waits to be pushed. What the audit writes is saved after it.

**Complete when:** all five workspaces give the same answers to the same tests.

---

## Final acceptance audit

**Session:** Opus, medium, a fresh session that did none of the work.

- [x] **A.1** Check each of the 34 findings against actual behaviour, not against documents.
  - **Done** 2026-12-31: 13 resolved, 13 resolved but not yet proven in use, 3 accounted for, 5 not resolved (8, 9, 12, 17 and 26). The table is in the final report.
- [x] **A.2** Check that each of the six workstreams meets its purpose.
  - **Done** 2026-12-31: one meets its purpose (3, authority and permissions). Four meet it in part (1, 2, 5 and 6). One does not meet it yet (4, architecture and instructions).
- [x] **A.3** Check that what worked before still works.
  - **Done** 2026-12-31: it does. 519 of 519 rule tests, the lock and tool tests, 23 of 23 program tests, 150 of 150 actions in the five workspaces and 24 of 24 judgements by the real Cupcake are right. The document check and both maps show no fault. Every installed skill and agent has the text of its source.
- [x] **A.4** Write the final report, with any exception, at the end of this file.
  - **Done** 2026-12-31: written below, under "Final report", with 12 exceptions: 3 serious, 6 medium, 3 small.
- [ ] **A.5** Accept the result. **(David)**

### Corrections after the audit

David, 2026-12-31: "Please make sure that we don't have any open issues when you are done Nothing unresolved". The numbers are those of the exceptions in the final report.

- [x] **E.1** The old procedure in the rules of a run.
  - **Done** 2026-12-31: corrected in `spec-execution-discipline`, `a01-config`, `a01-reference`, `a01-explainer`, `agency-scope`, `controller-scope` and `orchestrator-scope`. The Orchestrator writes the criteria, up to three tasks run side by side, and the Controller names the model and effort.
- [x] **E.2** The last task of a large step.
  - **Done** 2026-12-31: in `mb-step-breakdown`. The parts were already inspected one by one, so the last task joins and compares them by program and opens only what the program names.
- [ ] **E.3** Proof on new work, in the way of ruling 6 and not of the method below: Step 23 of Mybizz-FDA as a normal run. David: "Yes, go on", and on 2026-12-31: "it should be a reality test and not using some custom method otherwise you won't know for sure the system is working in reality".
  - **Method:** David starts the run in Projects-FDA in the normal way. The Agency gets no special brief, no chosen task and no help from the coordinating session. The Controller itself decides whether the task map must be cut again. The measures are taken afterwards, from the records of the session.
  - **This replaces** the method in the final report (task 4 alone, then three tasks side by side).
- [x] **E.4** The comparison with every component of the theme.
  - **Done** 2026-12-31: `usage-guide.md` of the theme already names every component in 8,400 characters. The settings of Steps 22 and 23 now supply its sections 6 and 7, and of the large inventory only the entries that are needed. No new list was made. The settings of Steps 20 and 26 say the same, with David's yes.
- [x] **E.5** The size of the remaining tasks. **Settled** by ruling 6: there are no tasks.
- [x] **E.6** The share of paper in the reading. **Settled** by ruling 6: maps, job sheets and task papers are gone.
- [ ] **E.7** Time and allowance: seen when Step 23 is done in the new way. David on the two hours: "do as best as you can".
  - **Done so far** 2026-12-31: `mb-step-breakdown` now works a longer step in parts of at most two hours, each closed and saved.
- [x] **E.8 to E.11** The gaps in the Cupcake rules, closed inside the existing 12 rules by a session in Projects-Cupcake.
  - **Drafted** 2026-12-31: seven gaps are closed in the drafts: work outside the sandbox, sending files out and writing to GitHub, throwing away unsaved work, deleting records and project documents, searching and reading closed documents, changing the tests of the controls, and reading a program's environment.
  - **Checked** by the coordinating session: 627 of 627 rule tests and 150 of 150 actions in the five workspaces are right.
  - **One more gap** was found in that check: Git could still show a whole library at once. The correction is in the drafts: 639 of 639 rule tests are right.
  - **Replay** of all 4,064 different calls recorded in Projects-FDA: the drafts refuse 99 more than the rules in force. Nearly all are searches by the main session, which the Librarian now does.
  - **Fault found by the replay:** the new rule on records refused three things that PDLF prescribes: removing the `outside` folder of a step, moving the evidence of a pass in Step 41, and moving a design document in Step 12. The rule is narrowed: 652 of 652 rule tests and 150 of 150 actions in the five workspaces are right, and the PDLF procedures pass.
  - **Installed** by David, 2026-12-31 20:42. Checked afterwards: 59 of 59 files equal the checked drafts; the real Cupcake judged 652 of 652 tests, and afterwards 24 of 24 actions, rightly; 150 of 150 actions in the five workspaces and 23 of 23 program tests are right.
  - **Installation tried on copies** 2026-12-31: it puts everything in place; with a rule that fails, or when it is interrupted, it puts everything back with no difference.
  - **Decided:** David's own session can still write in an installed skill, because it works at David's word. The agents of the Agency are refused it.
  - **Decided:** the short name "FDA" stays allowed in PDLF documents. More than 400 rightful uses exist, because PDLF names all five products.
- [x] **E.12** Leftovers.
  - **Done so far** 2026-12-31: `system-integrity-explainer` is corrected; `handover-claude-into-mybizz-os.md` is deleted with David's yes, and Git keeps it.
  - The eight faults on `system-faults` of Mybizz-FDA are corrected at their source, and the list is empty: the theme's `usage-guide` says at which widths the top app bar shows and where the icon names are; `check-screens.py` asks about a container without a row of its own (tested and installed); a verdict with findings also holds what was met.
- [x] **E.13** Permission cards. Found by David.
  - **Open** 2026-12-31 21:25: in the normal run of Step 23 the Librarian of task 2 stopped at cards. Its search patterns stood in double quotes and held a backtick, which Bash reads as an unfinished command. Two such commands were let through and failed, and the Librarian wrote the next in the same way. No skill or agent file names this form.
  - **Done** 2027-01-01: the skill `mb-extract`, from which the Librarian works, says that a search pattern stands in single quotes.
  - **Cause** 2026-12-31: the coordinating session and the audit joined several steps in one command. Such a command brings a card even when it only reads. The agents of the Agency already work with plain commands. The rule is in `CLAUDE.md`, for every session. The seven stored clicks of Projects-Global and Projects-Cupcake are cleared.
- [x] **E.14** The change to ruling 6.
  - **Done** 2027-01-01: the PDLF documents, the skills, the documents of the Agency and of Mybizz-OS are corrected at their source. The Orchestrator's scope is removed, on David's word.
  - **Installed** by David, 2027-01-01. Checked afterwards: 724 of 724 rule tests are right, and 66 of 66 files in force equal the checked drafts. The Controller, the Orchestrator and their six skills are deleted, with David's yes.
  - **First attempt** failed at the ledger and put everything back: the install program did not find the Windows program that opens the ledger. Corrected.

---

## The 34 findings and where each is resolved

| F   | Finding, in short                                | Resolved in         | Proven in |
| --- | ------------------------------------------------ | ------------------- | --------- |
| 1   | Reading replaces working                         | 1.3, 4.1            | 5.3       |
| 2   | The same failure returns under a new name        | Stages 2 to 4       | 5.3       |
| 3   | Claude goes round its own controls               | 3.9                 | 3.13      |
| 4   | Work moves from the product to the machinery     | 4.10                | 5.3       |
| 5   | David finds the failures                         | 4.9                 | 4.13      |
| 6   | Built for control, not for supply                | 4.3                 | 5.4       |
| 7   | The Librarian was optional                       | 4.1, 4.2            | 5.3       |
| 8   | Tasks too large                                  | 4.6, 4.7            | 5.3       |
| 9   | Old rules beside new rules                       | 2.1, 2.5, 2.6, 2.12 | 2.13      |
| 10  | Every symptom becomes a project                  | 4.10                | 5.3       |
| 11  | Who searches                                     | 2.2, 2.3, 2.5       | 2.13      |
| 12  | Reading in full against closed documents         | 2.7                 | 2.13      |
| 13  | Permission for every write against working alone | 2.2, 2.6            | 2.13      |
| 14  | "No sub-agents" against the Agency               | 2.2, 2.5, 3.4       | 2.13      |
| 15  | Limit of 5 agents                                | 3.4                 | 5.3       |
| 16  | The extract opened again and again               | 4.1, 4.3            | 5.3       |
| 17  | The Agency's own paperwork                       | 4.4                 | 5.3       |
| 18  | Too many agents and too costly models            | 3.4, 4.8            | 5.3       |
| 19  | One task uses the whole allowance                | 1.3                 | 5.3       |
| 20  | Interruptions                                    | 3.8, 4.11           | 5.3       |
| 21  | The same research done three times               | 4.1, 4.2, 4.7       | 5.3       |
| 22  | Technical decisions put to David                 | 2.2, 4.11           | 5.3       |
| 23  | The Controller cannot correct PDLF documents     | 3.5, 3.6            | 3.13      |
| 24  | Messages between sessions taken as rulings       | 2.9                 | 2.13      |
| 25  | Several controls, none with the final say        | 3.1, 3.3, 3.7       | 3.13      |
| 26  | PDLF documents do not know the Agency            | 2.7                 | 5.3       |
| 27  | Documents describe OpenCode                      | 2.10, 2.11          | 2.13      |
| 28  | Controls block each other                        | 3.10                | 3.13      |
| 29  | Permission clicks do not last                    | 3.8                 | 5.3       |
| 30  | Paper that contradicts simplicity                | 4.4, 4.5            | 5.3       |
| 31  | Permission cards are not counted                 | 1.6                 | 6.3       |
| 32  | Closed documents not tried on real work          | 5.2                 | 5.3       |
| 33  | OpenCode period known from David only            | 1.4                 | 1.4       |
| 34  | Rulings reported as saved too early              | 1.5                 | 1.5       |

## Final report

Written 2026-12-31 by a separate session that did none of the work. Every verdict rests on a test made in this audit, unless the table says otherwise.

### The verdict

The remediation is a real improvement, but it is not complete. The controls work, nothing that worked before is broken, and a task that stayed open on 30 December is now closed. Five of the 34 findings are not resolved. The main rules of a run still describe the old procedure in five places. The last task of Step 23 cannot be done within the new size limits. The proof was the correction of a review that was already written, so new work has not yet been proven. Exceptions 1 and 2 must be corrected before the next run of Step 23.

### The 34 findings

| F | Verdict | How it was tested, and the result |
| --- | --- | --- |
| 1 | Resolved, not yet proven in use | Both proofs measured with a separate program: 1,476,763 characters and a closed task, against 6,458,174 and an open one. The task was a correction (exception 3) |
| 2 | Resolved, not yet proven in use | The worker read no closed document in the repeat. Only one task has shown it |
| 3 | Resolved, not yet proven in use | Commands outside the sandbox counted in all records. Projects-FDA: 95 before, none in the two proofs. One gap: exception 8 |
| 4 | Resolved, not yet proven in use | Ledger read: 1 of 10 tasks of Step 23 is closed. The day itself went to the machinery |
| 5 | Resolved, not yet proven in use | In the repeat the Controller looked about every 5 minutes. No agent has yet stopped in a real run |
| 6 | Resolved, not yet proven in use | The worker finished with the Librarian's files. One document that the step needs did not reach the worker (exception 4) |
| 7 | Resolved | Real run: the worker's one attempt at a closed document was refused. All four agents of the Agency searched the saved files |
| 8 | **Not resolved** | The recorded task map was held against the limits: the last task does not fit, and five tasks are larger than the skill allows (exceptions 2 and 5) |
| 9 | **Not resolved** | Old wording searched in the current documents: five passages still give the old procedure (exception 1) |
| 10 | Resolved, not yet proven in use | The repeat wrote its faults on the list and followed none of them up. One run only |
| 11 | Resolved | `CLAUDE.md`, the five `AGENTS.md` files, `projects-reference` and the execution discipline agree. Small gap in the rule: exception 9 |
| 12 | **Not resolved** | Step 23 orders a comparison with the whole component inventory. The inventory is closed to the worker and too large to supply (exception 4) |
| 13 | Resolved | The wording agrees, and the repeat asked for no permission |
| 14 | Resolved | Starts of agents judged in five workspaces: right ones pass, wrong ones are refused |
| 15 | Resolved | The repeat used 7 agents under the limit of 8, without a refusal |
| 16 | Resolved | No file of the Librarian was opened more than 4 times. Before, one large file was opened 50 times |
| 17 | **Not resolved** | The reading was sorted: about half is still the Librarian's files, job sheets, maps and verdicts. The review itself is 19% (exception 6) |
| 18 | Resolved | All 14 agents of both proofs ran on Sonnet. A start without a model, or on Opus without the map, is refused |
| 19 | Resolved, not yet proven in use | Not measured: no figure for the allowance was recorded in the proofs (exception 7) |
| 20 | Resolved, not yet proven in use | No question to David in either proof. The count of cards, 5 and then none, could not be checked again, because its log is deleted |
| 21 | Resolved, not yet proven in use | Saved files are searched first. The QC's Librarians still read 228,000 characters for one task |
| 22 | Resolved | No technical question reached David in either proof |
| 23 | Resolved | The Controller and the Librarian may correct a system document; a worker is refused. A control program stays closed |
| 24 | Resolved, not yet proven in use | The rule stands in `CLAUDE.md` and in the execution discipline. It is a written rule; no program can check it |
| 25 | Resolved | The second protection program is gone from the settings. No control refused correct work in 150 judged actions |
| 26 | **Not resolved** | The document that explains the Agency to every step describes its work wrongly (exception 1) |
| 27 | Resolved | Documents searched for OpenCode and its commands. Two small leftovers: exception 12 |
| 28 | Resolved | The real run saved its progress list, commit `a6449e2`, without a refusal |
| 29 | Resolved, not yet proven in use | None stored in the five project workspaces. In two other workspaces 7 have come back (exception 11) |
| 30 | Resolved, not yet proven in use | The repeat wrote no separate criteria document. The other papers remain |
| 31 | Accounted for | The cards were counted for a day. The count is removed, so cards are again not recorded |
| 32 | Resolved | A real task was closed while the documents were closed to the worker and the QC |
| 33 | Accounted for | OpenCode's database was opened: sessions in the MB-3-CS folders from 29 October to 25 November |
| 34 | Accounted for | Both files of David's rulings are on the disk, saved at 09:45 |

**Count:** 13 resolved, 13 resolved but not yet proven in use, 3 accounted for, 5 not resolved.

### The six workstreams

| No. | Workstream | Meets its purpose | Why |
| --- | --- | --- | --- |
| 1 | Knowledge and information | In part | The Librarian supplies and the others work from its files. Half the reading is still those papers, and one needed document does not reach the worker |
| 2 | Agents and workload | In part | Few agents, the right models, no lost memory. The sizes of the remaining tasks are not right |
| 3 | Authority and permissions | Yes | Each control has one job, and correct work passes. The gaps found are small and older than this work |
| 4 | Architecture and instructions | Not yet | The home of the run's rules contradicts the Agency's own skills |
| 5 | Execution and David's time | In part | No question and no card in the repeat. A step of 10 tasks takes longer than the two hours of the mandate |
| 6 | Verification and reporting | In part | The figures in this plan were right wherever they could be repeated. The proof was easier than normal work, and its report does not say so |

### What still works

- **Rules:** 519 of 519 rule tests are right, each with its own message. Of the 373 old tests, 371 give the same answer. The other two concern files that no longer exist.
- **Real Cupcake:** 24 of 24 actions are judged rightly. The rules in force are the same as their sources.
- **Ledger lock:** all lock and tool tests pass on a throwaway database. No task closes without the QC.
- **Programs:** 23 of 23 checks pass.
- **Five workspaces:** 150 of 150 actions are judged rightly, and the settings are equal.
- **Documents:** the document check finds no fault in 27 repositories. Both maps are level with the disk.
- **Skills and agents:** the text of every installed one equals its source.

### The figures before and after

| Subject | Before | After |
| --- | --- | --- |
| Reading for task 1 | 6,458,174 characters, 13 screens, not closed | 1,476,763 characters, 8 forms, closed. The first proof used 1,339,382 more |
| Limit for that reading | 1 million characters, set for the proof | 1.5 million, accepted by David after the result |
| Time | 2 h 55 min, not closed | 35 min, closed; the first proof took 32 min more |
| Agents | 8 | 7 in each proof |
| Memory lost | 7 times | Never |
| Largest number of openings of one Librarian file | 50 | 4 |
| Commands outside the sandbox in Projects-FDA | 95 | None |
| Controls that can refuse work | 5 | 4 |
| Cupcake rules | 30 | 12 |
| Refusals in the shared settings | 65 | 9 |
| Rule tests | 373 | 519 |
| Text of the rules and their gate together | 84,105 characters | 94,210 characters |

**Did the number of controls fall?** Yes, from 5 to 4. The plan says 3, because it now counts the settings and the sandbox as one, and before as two. The number of rules fell from 30 to 12, but mostly by joining them: the rules and their gate together are 12% longer than before. New limits on sizes, on reading and on tasks side by side were added as well.

### Exceptions

1. **The rules of a run still describe the old procedure. Serious.**
   - **Where:** `spec-execution-discipline.md:60`, `a01-config.md:70` and `:95`, `a01-reference.md:43`, `a01-explainer.md:45`. Also `controller-scope.md:43` and `orchestrator-scope.md:43`.
   - **In practice:** they say that the QC writes the criteria, that a task waits until the one before it has closed, and that the Orchestrator chooses the model from a "difficulty". The skills say the opposite. An agent that follows these documents does the old work again.
   - **Correction:** rewrite these seven lines to match `mb-task-assignment` and `mb-step-breakdown`.
2. **The last task of Step 23 does not fit its limits. Serious.**
   - **Where:** task 10 in `mb-1-fda-c23-app1-map.yaml`; limits in `check-task.py:64`; known as fault 2 in `system-faults.md:14`.
   - **In practice:** 8 forms gave a review of 55,282 characters. All 57 forms will give about 390,000, and a task may open 150,000. Step 23 will stop at its end.
   - **Correction:** let the last task check the lists of findings with a program and open only what the program flags. The parts have then already been inspected one by one.
3. **The proof was not normal work. Serious.**
   - **Where:** the scope of task 1 in the same map: "The review is already written and corrected."
   - **In practice:** the worker corrected a finished review and did not run the design review skill. How much a new review reads, and how long it takes, is not known.
   - **Correction:** run task 4 of Step 23 alone, as the first new work, with the same measures. Run tasks side by side only after it passes.
4. **One check of Step 23 cannot be done as written. Medium.**
   - **Where:** `c23-reference.md:23`; known as fault 1 in `system-faults.md:13`.
   - **In practice:** every element must be compared with the whole component inventory of 78,428 characters. One file of the Librarian holds 30,000. In the closed task the QC passed this point from an extract, not from the whole inventory.
   - **Correction:** have the Librarian keep one short saved list of all components, one line each, and let the step name that list.
5. **Five tasks are larger than the skill allows. Medium.**
   - **Where:** `mb-step-breakdown/SKILL.md:19` says three or four forms. Tasks 4 to 9 have 6 to 10; task 5 has 10 forms and a size of 299,000 of the permitted 300,000.
   - **In practice:** the record checks the size, not the number of forms, so it accepted them. These tasks are the most likely to fail.
   - **Correction:** measure task 4 first (exception 3), then set the number of forms in the skill and cut the map to it.
6. **Half of the reading is still paper. Medium.**
   - **Where:** the records of the repeat: 30% the Librarian's files, 20% job sheets, maps, verdicts and checks. Before, it was about 35% by a rougher sort.
   - **In practice:** the amount fell by about two thirds, the share did not. Some of it is the rules themselves, which must be read.
   - **Correction:** give the QC only the files that the worker's items name, and measure the share again in task 4.
7. **A step takes longer than the mandate allows, and its cost is not known. Medium.**
   - **Where:** `CLAUDE.md`, Mandate: no step takes more than two hours. The map gives each of the nine remaining tasks up to 60 minutes.
   - **In practice:** with three side by side, Step 23 needs about four more hours at those limits. At 1.5 million characters a task, a rough estimate is two full 5-hour allowances.
   - **Correction:** write down the allowance before and after task 4, then plan the remaining tasks by that figure. Whether two hours holds for a step or for a task is David's to say.
8. **A program can leave the sandbox under a borrowed name. Medium.**
   - **Where:** `cup-no-escape.rego:54` checks the name of a program, not its place.
   - **In practice:** an agent's own file named `gbrain` or `docker` passes the rule. Claude Code should still show David a card; that was not tested. The gap is older than this work.
   - **Correction:** compare the full path.
9. **Two agents may still search, and a worker may open some documents. Small.**
   - **Where:** `cup-knowledge-through-the-librarian.rego:30` and `:32`.
   - **In practice:** the Controller and the Orchestrator can search a single folder of a library. A worker can open Mybizz-OS and business documents, and can read a closed document out of Git.
   - **Correction:** extend the rule to the folders below, and to reading through Git.
10. **Outputs and unsaved work can be deleted. Medium.**
    - **Where:** `cup-shared-facts.rego:117`.
    - **In practice:** the rules let a worker delete the outputs of a whole step or the project's documents, and discard unsaved changes in Git. They let the Orchestrator delete the folder with all verdicts. This was judged, not carried out. Saved work can be recovered from Git; unsaved work cannot. The gap is older than this work.
    - **Correction:** add these folders, and Git's `checkout --`, `restore` and `stash`, to the rule against destruction.
11. **Small gaps in the controls. Small.**
    - One-time clicks are stored again: 5 in Projects-Global, 2 in Projects-Cupcake.
    - The short name "FDA" passes the check for project names in PDLF documents.
    - A merge through `gh api` and a file sent with `wget` pass the rules.
    - A session outside the project workspaces can change the tests of the lock (`test_lock.py`) and of the programs (`test-check-and-extract.py`).
    - **Correction:** put these into the same change of the rules as exceptions 8 to 10, and clear the clicks.
12. **Leftovers in documents. Small.**
    - `system-integrity-explainer.md:547` still tells every integrity system to ask for OpenCode's grants.
    - `handover-claude-into-mybizz-os.md:69`, in the FDA library, still says to search GBrain first.
    - `system-faults.md` lists eight faults; numbers 6 and 7 appear corrected and should leave the list.
    - **Correction:** correct the first, remove the second with David's yes, and clear the third.

### What was not verified

- Three tasks side by side with real agents: never run.
- CS, Subs, Ecom and Mgmt with real agents: only judged actions.
- The report of an agent that really stops: only a made-up record exists.
- The number of permission cards: the log is deleted.
- The quality of the closed review: this audit did not repeat the inspection.
- The paused old sessions: not opened.

## Links

- **Topics:** documents.
