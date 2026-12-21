# `trap ... EXIT` in a pasted block fires at logout, not at the end of the block

When you paste a block into an interactive SSH session, it runs in your login shell. A
`trap 'rm -f /tmp/secrets.env' EXIT` set there fires when *the session* exits, so the temporary file
stays on disk for as long as you are logged in.

In pasted blocks, clean up explicitly at the end instead:

```bash
rm -f /tmp/secrets.env
```

`trap ... EXIT` is still right inside a script file run with `bash script.sh`, because there the shell
exits when the script does.
