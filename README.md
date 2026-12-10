# Letter to Your Future Self: One Crypto Lesson

A single Python script (`main.py`, stdlib only) that writes one short letter
to the writer's own future self into `entry.txt`.

## The entry

The letter is about one specific morning: buying a coin at the top because
the chart was green and the group chat was cheering, watching it halve by
lunch, and what the writer does differently now — writing one sentence on a
sticky note ("why this, why now") before buying anything, and not buying if
the sentence cannot be written.

## Run

```sh
python3 main.py
```

This writes `entry.txt` to `/output` (or to `$MAKEFUN_OUTPUT_DIR` when set).
The write is atomic and the output file is mode `0644`.

## License

MIT — see `LICENSE`.
