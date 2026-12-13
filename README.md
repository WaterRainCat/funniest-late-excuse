# funniest-late-excuse

One line: the funniest excuse for being late.

A tiny pure-Python (stdlib only) program that writes a single line
(1–200 characters) to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

To write somewhere else (for local testing), set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-test python3 main.py
cat /tmp/late-test/entry.txt
```

The line is validated for length and single-line-ness before writing,
written atomically (temp file + rename in the same directory), and the
output file is created with mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
