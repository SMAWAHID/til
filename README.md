# TIL

Short notes from running production apps on shared servers. One fix or lesson per note.

7 notes so far.

## bash

- [`trap ... EXIT` in a pasted block fires at logout, not at the end of the block](bash/trap-exit-fires-at-logout-in-ssh.md) - 2026-12-21

## linux

- [Check file access as the user that will use it](linux/check-file-access-as-the-owning-user.md) - 2026-12-21
- [Stop `apt-get install` from restarting services on its own](linux/needrestart-list-only.md) - 2026-12-21
- [Pick a UID nothing uses when adding a service user](linux/pick-an-unused-uid-for-new-service-users.md) - 2026-12-21

## pm2

- [`pm2 save` can drop other people's apps](pm2/pm2-save-can-drop-other-apps.md) - 2026-12-21

## postgres

- [Don't keep psql options in a plain shell variable](postgres/dont-keep-psql-options-in-a-variable.md) - 2026-12-21

## systemd

- [Services that start child processes want `KillMode=mixed`](systemd/killmode-mixed-for-services-with-children.md) - 2026-12-21
