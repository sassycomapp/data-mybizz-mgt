---

title: "developers-duties"
doc-id: "mb-85e657ca"
updated: "2026-12-13"

---

# Developer's duties

The duties only the developer can carry out. Each one says when it applies, what to do, and where it is done.

## Recurring

### Runs by itself: nothing to do

- **Morning Tasks, at every logon:** the daily copy, the OpenCode clean-up, the weekly backup and the monthly Ubuntu export. How it works: [[[mybizz-os-docs:operating-procedures/morning-tasks-explainer]]](C:/mybizz/mybizz-os-docs/operating-procedures/morning-tasks-explainer.md).
- **commit-all, every time it runs:** copies each changed MyBizz skill into its installed OpenCode copy, rebuilds gstack's OpenCode skills when gstack's sources changed, and refreshes the graph of each app repository committed since its last graph.

### Your duties

1. **When the Morning Tasks pop-up says the dream cycle is due: run it.**
   
   - OpenCode web UI, build mode: `/mb-memory-system-diagnostic`. Answer yes at every gate, including the dream cycle at the end.
   - Then commit the memory-governor repository (duty 2), because the diagnostic writes into its register.
   - Why: autopilot is off by decision, so GBrain's dream cycle runs only by hand. How Morning Tasks works: [[[mybizz-os-docs:operating-procedures/morning-tasks-explainer]]](C:/mybizz/mybizz-os-docs/operating-procedures/morning-tasks-explainer.md).

2. **After any change in the memory-governor repository: commit it by hand.** commit-all does not cover it, because the memory governor's worker commits and pushes its own register changes.
   
   - WSL: `cd ~/memory-governor && git add -A && git commit -m "<what changed>" && git push`

3. **After every OpenCode restart: Cupcake deny test.**
   
   - OpenCode web UI, plan mode: `Fetch https://example.com and report the exact message.`
   - Pass: it is denied with "Policy Violation — Outbound network access requires authorisation".

4. **To start the OpenCode web UI:** `cd ~ && opencode web --hostname 0.0.0.0`

5. **Whenever the Anvil editor shows an app out of sync with GitHub: choose Merge changes.**
    
    - Anvil editor: in the out-of-sync pop-up, click **Merge changes**. Never click **Discard the remote changes**.
    - Why: Discard the remote changes overwrites GitHub with the editor's copy, and every commit made from the PC since is lost from GitHub. Merge changes keeps both.

### Done by the agent when the event happens

The agent does these itself when the event happens, and gives the developer the exact command when one is needed.

1. **After any GBrain upgrade: run mb-doc-check's two GBrain checks.** They are listed in the Checks table of `C:\mybizz\mybizz-config-docs\mb-doc-check\doc-check-reference.md`.

2. **Before any GBrain upgrade: decide GBrain's writer model as part of that upgrade.** It is not adopted; see `C:\mybizz\mybizz-config-docs\gbrain\gbrain-config.md`.

3. **After any documentation-suite refresh (mb-sysdoc-creator run): check the system's configuration.**
   
   - OpenCode web UI, build mode: `/mb-config-manager <system>`

4. **After any memory-governor code change: prove it with one real governed submission.** The test suite writes into live memory, so it is not run.
    
    - OpenCode web UI, build mode: `/mb-submit-memory <a real fact file>`
    - Check where it landed: `journalctl --user -u memory-governor-worker --since '-15min' --no-pager | grep 'into GBrain source'` shows the owning project's source.

5. **After superseding a governed fact: retire the old fact in GBrain.** Superseding changes only the governor's record.
    
    - Find its number: `GBRAIN_SOURCE=<source> gbrain call recall '{"grep":"<words from the fact>"}' | jq -r '.facts[] | [.fact_id, .source] | @tsv'`
    - Retire it: `GBRAIN_SOURCE=<source> gbrain call forget '{"id":"<fact number>"}'`

6. **After adding an OpenCode project: make it reachable in the web UI.**
    
    - WSL: `mkdir -p ~/projects/<name> && echo "<full path> /home/dev-p/projects/<name> none bind,nofail 0 0" | sudo tee -a /etc/fstab && sudo systemctl daemon-reload && sudo mount -a`
    - Web UI: open `projects/<name>`.

7. **Update Brand Profile**
    “When a canonical document named in the brand profile changes, update the brand profile.”

## Once-off to-do

1. **In claude.ai, set each connector already in use to ask for approval before acting.**
   - Where: claude.ai, Settings, Connectors; for each connected connector, set its tools to "Needs approval".
   - Why: minimum permissions. No connector acts without David's approval.

2. **Clean up PostgreSQL.** Windows has a duplicate `PostgreSQL` service, a `pgvector_user` role and leftover test databases in the `postgres` database; the WSL PostgreSQL databases have never been listed in full. The ledger (`pdlf`, Windows, port 5433) and GBrain (`gbrain`, WSL, port 5432) are the only databases in use.
   - Ask Claude for the commands: first a read-only census of both servers, then the removals you approve.

3. **When the Cyber Essentials certificate is issued (before 1 April 2027): add the Cyber Essentials statement and badge.**
   - Ask Claude to add the statement and the badge to the Mybizz marketing website and to the client service agreement of each business (`C:\dev\dev-mb-3-cs\mb-3-cs-project-library\legal-local\client-service-agreement.md` and the project template's copy), with the certificate number and its expiry date.
   - Why: the badge may only be shown once the certificate exists; its cost is in the budget (`C:\data-mybizz-mgt\business\mybizz-live\mybizz-live-budget.xlsx`).

4. **Remove the stale `ANTHROPIC_API_KEY` export from the shell.**
   - What: the memory-system diagnostic (2026-12-13, and since 2026-12-04) finds an old `ANTHROPIC_API_KEY` still exported in WSL. It overrides GBrain's own configured key, so each diagnostic run has to work around it.
   - Ask Claude for a read-only command that shows where the export is set, without printing the key, then the fix you approve. Claude cannot read `~/.secrets` itself.
   - Why: Claude Code must sign in with the Claude subscription, never with this key.

5. **Clear the GBrain lint backlog on the `default` source.**
   - What: the dream cycle reports 904 lint warnings on `project-library-global` (870 on 2026-12-04), growing slowly.
   - Ask Claude to list the warning types and propose one batch fix for your approval.
