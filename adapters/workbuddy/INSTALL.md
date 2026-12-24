# WorkBuddy adapter

WorkBuddy supports importing local skills and invoking skills/commands from a task. Import a ZIP containing the canonical `humanizer/` folder, or import the canonical folder according to the client’s current Skills UI.

After import, create a new task and explicitly call `/humanizer` if automatic matching does not trigger. Test a task that creates or edits a local artifact; verify the artifact and execution log in WorkBuddy before considering the adapter usable.

Do not add MCP tools to Humanizer just to install it. WorkBuddy’s connectors and tools belong in separate skills; Humanizer supplies the interaction and execution policy.
