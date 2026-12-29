---

title: "developers-duties"
doc-id: "mb-85e657ca"
updated: "2026-12-15"
type: record
aliases: ["mb-85e657ca"]

---

# Developer's duties

The duties only the developer can carry out. Each one says when it applies, what to do, and where it is done.

## Recurring

### Runs by itself: nothing to do

- **Morning Tasks, at every logon:** the OpenCode clean-up and the weekly backup to Google Drive. How it works: [[[mybizz-os-docs:operating-procedures/morning-tasks-explainer]]](C:/mybizz/mybizz-os-docs/operating-procedures/morning-tasks-explainer.md).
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
