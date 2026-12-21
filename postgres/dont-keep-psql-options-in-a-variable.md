# Don't keep psql options in a plain shell variable

`PSQL="psql -h db -U app -d main"` then `$PSQL -c "..."` breaks as soon as a value has a space or quote,
and it relies on word splitting. Use a function so the arguments stay intact:

```bash
P() { psql "host=db user=app dbname=main" "$@"; }
P -c 'select count(*) from users;'
```

The password still comes from `PGPASSWORD` or `~/.pgpass`, never from the command line.
