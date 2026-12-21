# Check file access as the user that will use it

`[ -x /home/app/run.sh ]` run as yourself can say "missing" when the file exists: if `/home/app` is mode
`750`, you can't even see inside it. Run the check as the user that matters:

```bash
sudo -u app test -x /home/app/run.sh && echo ok || echo "not executable for app"
```

The same goes for "can anyone else read this .env?": test it as an unprivileged user
(`sudo -u nobody cat file >/dev/null 2>&1 && echo READABLE`) instead of reasoning from `ls -l`.
