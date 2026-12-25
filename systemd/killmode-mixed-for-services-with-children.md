# Services that start child processes want `KillMode=mixed`

With the default `KillMode=control-group`, systemd sends SIGTERM to every process at once, so the main
process can't shut its children down cleanly. With `KillMode=process`, children can be left running after a
restart. A self-hosted GitHub Actions runner showed this as a "Session Conflict" when the old listener was
still alive.

```ini
[Service]
KillMode=mixed
```

`mixed` sends SIGTERM to the main process only. As soon as that process exits, or the stop timeout runs out,
whatever is left in the group gets SIGKILL. So the main process has to wait for its children before it exits.
