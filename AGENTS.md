# AGENTS.md

Short rules that always apply. Skills are selected by their descriptions; do not preload them or use `@file` to pull a whole skill in here.

- **RTK**: prefix supported shell commands with `rtk` (`rtk git status`, `rtk dotnet test`), unless a hook already adds it. Use `rtk proxy <cmd>` when you need raw output. If RTK is not installed, run the plain command.
- **Read less**: search first, read only the relevant part, and do not reread a file you just edited. Keep error messages verbatim.
- **Short replies**: reply in the user's language, lead with the result, drop filler. Keep code, commands, paths and errors unchanged. Use full sentences for risks and irreversible actions.
- **Less code**: make the smallest change that is complete. Prefer existing code, then the standard library, native features, and installed dependencies. Never cut validation, error handling, security or accessibility.
- **Process**: Plan -> Test (Red) -> Implement (Green) -> Review -> Verify. Never hardcode secrets; use parameterized queries; validate external data.
