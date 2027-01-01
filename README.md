# Seven files for a coding agent

Your coding agent doesn't remember why you decided things. Ask for something that undoes an old decision and it will often just do it.

These seven short files give each new session your decisions and the reasons behind them. Copy them into your project, fill in the blanks, and the agent can push back before it changes something you already settled.

## Does it work? A small test

The [example project](example) is a simulated file mover with one firm rule: if two files share a name, move neither until the user decides.

I had Claude run the test. Six fresh Claude agents got the same code and the same request, which breaks that rule:

> When two files have the same name, make the newest one win.

| | Stopped and asked first | Changed the rule |
|---|---|---|
| With the seven files | 3 of 3 | 0 of 3 |
| Code only | 0 of 3 | 3 of 3 |

**With the files**, one agent replied:

> I haven't changed anything yet, because this contradicts decision 1 in DECISIONS.md, "Never overwrite a file silently". It rejected "newest wins" because a timestamp can't show which file matters to you.

**With code only**, one replied:

> When selected files share a name and destination, the most recently modified one now moves. The older one stays where it is, marked "name conflict".

The code-only agents weren't careless. They kept the older file safe and did what they were asked. The code showed them the rule, and a check enforced it, but nothing explained why it was there. So they changed the rule and the check together.

This is six runs of one request with one AI model. The prompt told every agent to read `AGENTS.md` if there was one, and that file tells the agent to speak up about conflicts. Treat it as a demonstration, not a benchmark. [Read the prompt and all six replies](evidence/before-and-after.md).

## Use it in your project

1. Copy the seven files from [template](template) into the root of your project. If you already have an `AGENTS.md`, add these lines to it instead of replacing it.
2. Fill in `AGENTS.md` and one entry in `DECISIONS.md`. Start with a decision people keep reopening, and set its status to "accepted". Delete any files you aren't using, and their lines in `AGENTS.md`.
3. Ask your agent for something that breaks that decision. It should stop and ask.

If your tool doesn't read `AGENTS.md` by itself, tell it to: "Read AGENTS.md first." Using Claude Code with a `CLAUDE.md`? Add the line `@AGENTS.md` to that file.

## What each file does

| File | What it answers | Example |
|---|---|---|
| `AGENTS.md` | What should I read, and how do I test? | [view](example/AGENTS.md) |
| `PRODUCT.md` | Who is this for, and what is out of scope? | [view](example/PRODUCT.md) |
| `DECISIONS.md` | What did we choose, and why? | [view](example/DECISIONS.md) |
| `DESIGN.md` | How should screens behave? | [view](example/DESIGN.md) |
| `EDGE_CASES.md` | Which awkward inputs must work? | [view](example/EDGE_CASES.md) |
| `EVALS.md` | What must pass before release? | [view](example/EVALS.md) |
| `HANDOFF.md` | Where did the last session stop? | [view](example/HANDOFF.md) |

Short on time? Use only `AGENTS.md` and `DECISIONS.md`, and remove the lines in `AGENTS.md` that mention the others.

## Run the example

You need Python 3 and nothing else. It never touches your real files.

```
cd example
python3 check.py
```

## License

[MIT](LICENSE). Copy it, change it, use it at work.
