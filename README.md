# Left Behind by Me

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

A one-line entry for the make.fun bounty **"The Funniest Excuse You Overslept With"**.

The alarm did its job — it just woke the wrong version of me. My dream self got ready, commuted, and left the real me behind in bed.

## Run

```bash
python3 main.py
```

The program writes a single line of UTF-8 text to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or to `/output` when that variable is not set. It creates the output directory if needed and sets the file mode to `0644`.

To write somewhere else for a quick test:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/overslept-excuse-test python3 main.py
cat /tmp/overslept-excuse-test/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
