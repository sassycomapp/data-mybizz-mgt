---
title: "system-remedial-plan"
doc-id: "mb-a18546b0"
updated: "2026-12-31"
type: record
tags: ["documents"]
aliases: ["mb-a18546b0"]
---

# System Remedial Plan

**Purpose:** The checklist and devlog of the system-wide remediation. It is the only progress record of this work.

**How to read it:** `[x]` is finished, `[ ]` is not. Each finished item carries a line **Done**, with the date, what was done and the result. Numbers after **F** are the original findings; the list of findings is at the end.

**Goal:** one simple, integrated, efficient and reliable system. Simple, secure, robust, fit for purpose.

## Where it stands

| Stage | Subject | State |
|---|---|---|
| Phase 1 and 2 | Workflow designed and approved | Finished |
| 1 | Safe starting point | Under way |
| 2 | One set of instructions | Not started |
| 3 | Fewer controls | Not started |
| 4 | Lighter Agency | Not started |
| 5 | Proof on real work | Not started |
| 6 | The other workspaces | Not started |
| Audit | Final acceptance audit | Not started |

**Waiting for David:** the one command of items 1.2 and 1.6.

## David's rulings for this work (2026-12-31)

1. Claude may start the session in `Projects-Cupcake` that drafts the new rules, for this remediation only. David alone installs the rules.
2. A system fault that does not stop the task waits until the next planned stop. A fault that stops the task or threatens security is corrected at once.
3. Outside a PDLF run, one approval covers a whole named list of files until that work is done. Auto mode stays forbidden.
4. PDLF is project agnostic and builds five applications. A Controller that works in one application may correct PDLF and Mybizz-OS documents, but every correction must be right for all five. It never changes a control program.
5. The Librarian's saved files are searched first, in the project's `pdlf-outputs\{step}\librarian` folders, for every step and every application. The system's own documents are opened only for what those files do not hold.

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
- [ ] **1.2** Save every repository with `commit-all.sh`. **(David)**
  - **Ready:** the command is given to David.
- [x] **1.3** Record the starting figures: reading, agents, time, refusals, controls. (F1, F19)
  - **Done** 2026-12-31: written in the table at the end of this stage. Stage 5 and the final audit compare with it.
- [x] **1.4** Look once for session records of the OpenCode period of MB-3-CS. (F33)
  - **Done** 2026-12-31: the records exist, in OpenCode's own database, and were read without changing them. Finding 33 is settled.
  - **Confirmed:** 12 sessions between 29 October and 25 November took the application from Step 1 to Step 22, on a light GLM model. No sub-agent was used.
  - **Confirmed:** the cost came from reading. The sessions opened 9.5 million characters, and the model went over its own history for about 870 million tokens.
  - **Different from David's account:** 52 questions were put to David. About half were technical, such as a syntax error or a program that did not start.
- [x] **1.5** Confirm that David's rulings are saved in Claude's memory. (F34)
  - **Done** 2026-12-31: checked on the disk. `agent-use-mandates.md` and `who-searches-reads-decides.md` were saved at 09:45, and the memory index names both.
- [ ] **1.6** Start a temporary count of permission cards. Stage 6 removes the count. (F31) **(David installs)**
  - **Ready:** built in `C:\temp\card-count` and tested on a copy of the settings. It adds one line per card to a list, decides nothing, and can be taken out completely. The command of 1.2 turns it on.

**Complete when:** every repository is saved, the figures are written below, and the card count records a card.

### Starting figures

| Subject | Figure on 2026-12-31 | Source |
|---|---|---|
| Step 23, tasks closed since 28 December | 0 of 8 | Ledger record in the FDA devlog |
| Reading for task 1 on 30 December (13 screens) | 6.46 million characters, 8 agents, all Sonnet | Agents' own session records |
| Share of that reading spent on the Agency's own papers | About 35%; the review itself about 20% | The same, sorted roughly |
| Times the extract was opened | 50, by 8 agents | The same |
| Agents that lost their memory in that task | 5: both workers twice, three QCs once | The same |
| Time for that task, not finished | About 2 hours 55 minutes | The same |
| Allowance used, with Claude's own work beside it | About 97% of one 5-hour limit, 14% of a week | Claude's usage display |
| Refusals by the controls in the recorded sessions | 55 | Session records |
| Commands run outside the sandbox | At least 216, in six sessions | Session records |
| Messages from David that only confirmed something | At least 63 of 479 | Session records |
| Cupcake rules, and their tests | 30 rules, 373 tests | The folder of the rules |
| Controls that can refuse work | 5 | Settings, sandbox, second protection program, Cupcake, ledger lock |
| Stored one-time permission clicks | 26 in Projects-FDA, 99 in Projects-Global | The settings files |
| Permission cards shown | Not recorded until item 1.6 | None |

---

## Stage 2: One set of instructions

**Session:** Sonnet, medium. **Expected result:** each subject has one rule, and the old wording is gone.

- [ ] **2.1** Write the one rule for each subject, before any file is changed: searching, reading, approval, agents and models, saving, faults during a task, messages between sessions. (F9)
- [ ] **2.2** Correct `CLAUDE.md`: searching, approval of a named list, agents, faults that wait, and only intent goes to David. (F11, F13, F14, F22)
- [ ] **2.3** Correct the five project `AGENTS.md` files: the Librarian searches, and its saved files come first. (F11)
- [ ] **2.4** Put the six files of 2.2 and 2.3 in place. **(David, one command)**
- [ ] **2.5** Correct `projects-reference` and the two session checklists: agents, searching and saving. (F9, F11, F14)
- [ ] **2.6** Correct `pdlf-build-plan` and `pol-memory-and-knowledge`: approval, saving and searching. (F9, F13)
- [ ] **2.7** Correct `a01-config`, `c20-config`, `c22-config`, `c23-config` and `spec-execution-discipline`: reading, and the model of the QC. (F12, F26)
- [ ] **2.8** State in `spec-execution-discipline` that a correction to PDLF must be right for all five applications, and that project facts stay in the project's library. (Ruling 4)
- [ ] **2.9** State that text from another session is Claude's text, never David's ruling. (F24)
- [ ] **2.10** Correct the Mybizz-OS documents that present OpenCode as the present system: `mybizz-os-explainer`, `skills-catalog`, `daily-ops`, `opencode-reset-management`, `system-integrity-explainer`, `system-integrity-operating-guide`, `memory-master-explainer`, `repo-organization`, `wsl-path-references`, `morning-tasks-explainer`. (F27)
- [ ] **2.11** Do the same in the Cupcake, GStack, Graphify and GBrain documents, and correct the outdated state in `mb-1-fda-config`. (F27)
- [ ] **2.12** List old working papers that still give instructions, for David's decision on removal. (F9)
- [ ] **2.13** Test: search every current document for the old wording. Test: the document check accepts every changed file.

**Complete when:** the search finds no two current instructions that disagree on the subjects of 2.1.

---

## Stage 3: Fewer controls

**Session:** Opus, high, in `Projects-Cupcake`. **Expected result:** three controls, each with one job.

| Control | Its only job |
|---|---|
| Claude Code settings and sandbox | Where files may be written, and what stays secret |
| Cupcake | Who may do what, and what is reserved for David |
| Ledger lock | No task closes before the QC passes it |

- [ ] **3.1** Compare the 30 Cupcake rules, the settings, the sandbox and the second protection program line by line. Give every protection one home. (F25)
- [ ] **3.2** Show David in plain words what is merged and what is removed. **(David decides)**
- [ ] **3.3** Merge the 30 rules into about 12, with their tests. (F25)
- [ ] **3.4** Replace the limit of 5 agents per session with 8 per task. Allow Opus where the approved task map names it. (F14, F15, F18)
- [ ] **3.5** Allow the Controller and the Librarian to correct PDLF and Mybizz-OS documents from a project workspace. Control programs stay closed. (F23)
- [ ] **3.6** Refuse a project's name or facts in a PDLF document that is corrected from a project workspace, so that PDLF stays right for all five applications. (Ruling 4)
- [ ] **3.7** Remove `protected-files-hook.sh`, after 3.2, because Cupcake holds the same rule. (F25)
- [ ] **3.8** Find what still causes permission cards. Replace the 125 stored one-time clicks with one short list. (F20, F29)
- [ ] **3.9** Settle which programs may run outside the sandbox. Everything else stays inside. (F3)
- [ ] **3.10** Test that a progress list written by `pdlf-task.py` is accepted when it is saved. (F28)
- [ ] **3.11** Test every rule both ways: forbidden actions are refused, normal agent work passes.
- [ ] **3.12** Install the new controls. **(David, one command)**
- [ ] **3.13** Repeat the tests on the installed controls, and bring `cupcake-config` and `cupcake-reference` level with them.

**Files:** the Cupcake rules and tests, `cupcake-gate.py`, `protected-files-hook.sh`, `agent-limits.sh`, `agent-limits.json`, Claude Code's shared settings and the settings of the workspaces.

**Complete when:** every forbidden action is refused, every normal action passes, and routine work causes no permission card.

---

## Stage 4: Lighter Agency

**Session:** Sonnet, high. **Expected result:** each agent receives what it needs once, in small files.

- [ ] **4.1** Make the Librarian search the saved files of all steps of the project first, and the system's documents only for what is missing. A saved passage is used only while its source is unchanged. (F1, F7, F16, F21, ruling 5)
- [ ] **4.2** Make every agent look in the Librarian's folder of its step before it asks the Librarian. (F7, F21, ruling 5)
- [ ] **4.3** Have the Librarian supply small files by subject. Each item of a task names only the files it needs. (F6, F16)
- [ ] **4.4** Put the acceptance criteria in the job sheet, and end the separate criteria document and its agent start. (F17, F30)
- [ ] **4.5** Remove any other paper of a task that nobody uses. (F30)
- [ ] **4.6** Set the size of a task so that one agent finishes it without losing its memory. (F8)
- [ ] **4.7** Limit the second inspection to the corrections and what they touch. (F8, F21)
- [ ] **4.8** Name the model and effort of every agent in the task map: Sonnet where possible, Opus where necessary. (F18)
- [ ] **4.9** Make the Controller report a stopped agent within 10 minutes, with the existing `mb-run-monitor` and `agency-watch.py`. (F5)
- [ ] **4.10** Apply ruling 2 in `mb-fault-correction`: a fault that does not stop the task goes on one list for the planned stop. (F4, F10)
- [ ] **4.11** Limit what reaches David to intent, reserved decisions and gates. (F20, F22)
- [ ] **4.12** Install the changed agents, skills and programs. **(David, one command)**
- [ ] **4.13** Test: the existing program tests pass. Test: a question already answered is served from the saved files. Test: a deliberately stopped agent is reported.

**Files:** the four agent definitions, the Agency's skills, `agency-reference`, `agency-config`, `agency-plan`, `agency-devlog`, `check-task.py`, `extract.py`, `pdlf-task.py`, `agency-watch.py`.

**Complete when:** all tests of 4.13 pass.

---

## Stage 5: Proof on real work

**Session:** Projects-FDA, Controller on Opus, high; at most 8 agents, all on Sonnet. **Limit:** 60 minutes.

- [ ] **5.1** Divide task 1 of Step 23 into three smaller tasks.
- [ ] **5.2** Carry out the first one: the frame, f-010, f-006 and `DESIGN.md`. (F32)
- [ ] **5.3** Measure the result against the table below. (F1, F2, F19)
- [ ] **5.4** Check independently whether the QC missed anything. (F6)
- [ ] **5.5** Correct the cause of any failure, and repeat the proof once if needed.

| Measure | Must be |
|---|---|
| Task | Closed in the ledger, with no open finding |
| Reading by all agents together | Under 1 million characters |
| Memory lost by an agent | Never |
| Closed document opened | Never |
| Technical questions to David | None |
| Routine permission cards | None |

**Complete when:** every measure is met.

---

## Stage 6: The other workspaces

**Session:** Sonnet, medium. **Expected result:** the same behaviour in all five applications.

- [ ] **6.1** Apply the same settings to CS, Ecom, Subs and Mgmt.
- [ ] **6.2** Run the same tests in all five workspaces.
- [ ] **6.3** Remove the temporary card count and record its result. (F31)
- [ ] **6.4** Bring the maps and the catalogue level with the changed documents.
- [ ] **6.5** Save every repository with `commit-all.sh`. **(David)**

**Complete when:** all five workspaces give the same answers to the same tests.

---

## Final acceptance audit

**Session:** Opus, medium, a fresh session that did none of the work.

- [ ] **A.1** Check each of the 34 findings against actual behaviour, not against documents.
- [ ] **A.2** Check that each of the six workstreams meets its purpose.
- [ ] **A.3** Check that what worked before still works.
- [ ] **A.4** Write the final report, with any exception, at the end of this file.
- [ ] **A.5** Accept the result. **(David)**

---

## The 34 findings and where each is resolved

| F | Finding, in short | Resolved in | Proven in |
|---|---|---|---|
| 1 | Reading replaces working | 1.3, 4.1 | 5.3 |
| 2 | The same failure returns under a new name | Stages 2 to 4 | 5.3 |
| 3 | Claude goes round its own controls | 3.9 | 3.13 |
| 4 | Work moves from the product to the machinery | 4.10 | 5.3 |
| 5 | David finds the failures | 4.9 | 4.13 |
| 6 | Built for control, not for supply | 4.3 | 5.4 |
| 7 | The Librarian was optional | 4.1, 4.2 | 5.3 |
| 8 | Tasks too large | 4.6, 4.7 | 5.3 |
| 9 | Old rules beside new rules | 2.1, 2.5, 2.6, 2.12 | 2.13 |
| 10 | Every symptom becomes a project | 4.10 | 5.3 |
| 11 | Who searches | 2.2, 2.3, 2.5 | 2.13 |
| 12 | Reading in full against closed documents | 2.7 | 2.13 |
| 13 | Permission for every write against working alone | 2.2, 2.6 | 2.13 |
| 14 | "No sub-agents" against the Agency | 2.2, 2.5, 3.4 | 2.13 |
| 15 | Limit of 5 agents | 3.4 | 5.3 |
| 16 | The extract opened again and again | 4.1, 4.3 | 5.3 |
| 17 | The Agency's own paperwork | 4.4 | 5.3 |
| 18 | Too many agents and too costly models | 3.4, 4.8 | 5.3 |
| 19 | One task uses the whole allowance | 1.3 | 5.3 |
| 20 | Interruptions | 3.8, 4.11 | 5.3 |
| 21 | The same research done three times | 4.1, 4.2, 4.7 | 5.3 |
| 22 | Technical decisions put to David | 2.2, 4.11 | 5.3 |
| 23 | The Controller cannot correct PDLF documents | 3.5, 3.6 | 3.13 |
| 24 | Messages between sessions taken as rulings | 2.9 | 2.13 |
| 25 | Several controls, none with the final say | 3.1, 3.3, 3.7 | 3.13 |
| 26 | PDLF documents do not know the Agency | 2.7 | 5.3 |
| 27 | Documents describe OpenCode | 2.10, 2.11 | 2.13 |
| 28 | Controls block each other | 3.10 | 3.13 |
| 29 | Permission clicks do not last | 3.8 | 5.3 |
| 30 | Paper that contradicts simplicity | 4.4, 4.5 | 5.3 |
| 31 | Permission cards are not counted | 1.6 | 6.3 |
| 32 | Closed documents not tried on real work | 5.2 | 5.3 |
| 33 | OpenCode period known from David only | 1.4 | 1.4 |
| 34 | Rulings reported as saved too early | 1.5 | 1.5 |

## Links

- **Topics:** documents.
