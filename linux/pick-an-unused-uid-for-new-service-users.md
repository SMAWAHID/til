# Pick a UID nothing uses when adding a service user

`useradd` hands out the next free ID in `/etc/passwd`, often 1001. But container images commonly run as
UID 1001 too, so files written by that container on a bind mount suddenly belong to your new user.

Before creating the user, check an ID against users, running processes and files:

```bash
ID=2147
getent passwd "$ID" ; ps -eo uid= | grep -qx " *$ID" && echo "process uses $ID"
sudo find / -xdev -uid "$ID" -print -quit 2>/dev/null
sudo useradd --uid "$ID" --system --create-home runner
```
