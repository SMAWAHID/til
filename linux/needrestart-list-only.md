# Stop `apt-get install` from restarting services on its own

On Ubuntu, `needrestart` can restart services after an `apt-get install`, which on a shared server can
mean restarting something other apps depend on. Ask it to only list them:

```bash
sudo NEEDRESTART_MODE=l apt-get install -y <package>
```

Then restart only the services you have checked, by name.
