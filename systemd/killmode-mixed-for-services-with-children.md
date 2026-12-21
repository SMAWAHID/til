# Services that start child processes want `KillMode=mixed`

With the default `KillMode=control-group`, systemd sends SIGTERM to every process at once, so the main
process can't shut its children down cleanly. With `KillMode=process`, children can be left running after a
restart. A self-hosted GitHub Actions runner showed this as a "Session Conflict" when the old listener was
still alive.

```ini
[Service]
KillMode=mixed
```

`mixed` sends SIGTERM to the main process only, then SIGKILL to whatever is left in the group after the
timeout.
