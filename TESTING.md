# Testing and compatibility

The core package is instruction-only and can be statically checked without credentials. Platform status must be recorded from a fresh client session:

1. install or load the adapter;
2. ask the client to identify one Humanizer rule;
3. verify the returned text and any produced artifact;
4. record client version, date, and environmental blockers.

Do not report a platform as live-tested solely because an adapter file exists.
