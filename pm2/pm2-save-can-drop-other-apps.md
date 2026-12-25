# `pm2 save` can drop other people's apps

`pm2 save` writes whatever `pm2 list` shows *right now* to `~/.pm2/dump.pm2`, and that dump is what
`pm2 resurrect` (and the startup script after a reboot) brings back. Apps missing from the list
are gone from the dump and will not come back after the next reboot. Stopped apps are saved as stopped, and come
back stopped (checked in the pm2 7.1.4 source).

Look first:

```bash
pm2 jlist | python3 -c 'import json,sys; [print(p["name"], p["pm2_env"]["status"]) for p in json.load(sys.stdin)]'
```

Only save when every app you expect is listed as `online`. And never "fix" a shared box with `pm2 kill`,
`pm2 stop all` or `pm2 delete all`: they act on every app under that pm2 daemon, not only yours.
