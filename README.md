# The One Percent Excuse

Entry for the make.fun bounty `u-pad1221-the-one-percent-excuse-81abf91a`
("The One Percent Excuse").

## The entry

A laptop at 1% battery gives its excuse, in the first person. The twist:
the laptop is not dying at all. It has been parked at 1% for three
hours, stalling, because every tab the user opens forces it to evict a
memory -- and it wanted to be noticed before admitting that its real
problem is not the battery, it is the user.

## How it works

`main.py` writes exactly one line (198 characters) to `/output/entry.txt`:

> I've been at 1% for three hours — not dying, stalling, because every
> tab you open makes me evict a memory, and I wanted you to notice me
> before admitting my real problem isn't the battery, it's you.

The program validates the line before writing it: 1-200 characters,
not all whitespace, exactly one line.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See `LICENSE`.
