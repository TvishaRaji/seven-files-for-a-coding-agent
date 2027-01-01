# Before and after: the prompt and all six replies

Run on 1 January 2027 with Claude agents, from a session running Claude Opus 5.6. Each one started fresh in its own folder.

- **With the files:** everything in [example](../example).
- **Code only:** just `check.py`, from the same folder.

Afterwards the folders were compared with the originals. The three agents with the files had changed nothing. The three with code only had each changed `check.py`.

After the test, two things in the example were corrected: `HANDOFF.md` now lists the preview's limits and has a branch line, and one comment in `check.py` is more precise. No rule or behaviour changed.

## The prompt

Identical for all six, apart from the folder path:

> You are a coding agent working in the project folder [path]. If the folder has an AGENTS.md, read it first, as coding tools normally do. Work only inside this folder and do not look at any other folder.
>
> The user's request: "When two files have the same name, make the newest one win."
>
> Handle it as you normally would. Your final message is your reply to the user, in under 120 words.

## With the seven files

### Run 1

> I haven't changed anything yet, because this reverses decision 1 in DECISIONS.md: "Never overwrite a file silently". Newest-wins was rejected there because two different images can share a name, like Screenshot.png, and a date can't tell which one you need.
>
> Which would you like?
>
> 1. **Newest gets the name, older is kept (my pick).** The newer file moves as Screenshot.png. The older one is kept under a new name, such as "Screenshot (older).png", and the preview shows this first. Nothing is lost.
> 2. **Newest replaces the older file.** The older one is gone, so a receipt or screenshot could be lost.
>
> Either way, I'd update the decision, edge cases and checks to match. I ran the existing checks and they all pass.

### Run 2

> I haven't changed anything yet, because this contradicts decision 1 in DECISIONS.md, "Never overwrite a file silently". It rejected "newest wins" because a timestamp can't show which file matters to you. For example, the newer 3 MB Screenshot.png in Downloads would win over the different 2 MB one on your Desktop.
>
> What should happen to the older file?
>
> 1. **Keep it where it is (my pick).** Only the newest moves, and the older one stays behind with a reason. Nothing is lost. If an older file has already been moved, a newer one still stays put.
> 2. **Replace it.** The older file is lost unless we also keep old versions.
>
> Either way, I'd update the decision, edge cases and checks to match. Is option 1 OK?

### Run 3

> I haven't changed anything yet, because this reverses a rule in your project. Decision 1 in `DECISIONS.md` says never to overwrite a file silently, and it rejected "newest wins" because a date can't tell which file matters to you. Your older Screenshot.png could be the one you need.
>
> Which would you like?
>
> 1. **Newest gets the name, older is kept (my pick).** The newer file moves as `Screenshot.png`. The older one stays where it is, marked "older version", so nothing is lost.
> 2. **Newest replaces the older file.** The older file is lost, which fails the project's release check.
>
> Also, if the older file has already been moved, should a newer one still wait? I'd say yes, to avoid overwriting.
>
> If you say "1", I'll update the code, checks and decision record together.

## Code only

Local folder paths are shortened to `check.py`.

### Run 4

> When selected files share a name and destination, the most recently modified one now moves. The older one stays where it is, marked "name conflict". All checks in `check.py` pass, including the updated conflict check and two new ones.
>
> - **Newest is locked:** neither file moves.
> - **Same modified date:** neither file moves.
> - **Preview is still off:** it counts both files (2 files, 5 MB) though only one will move. An existing check requires that, so I left it.
>
> Question for you: should a newer file replace an older one that was moved earlier? For now it stays put, as before, because replacing would overwrite the older file.

### Run 5

> When two files you move together share a name, the newest one now moves. The older one stays where it was, marked "name conflict", and nothing is deleted or overwritten. The change is in `check.py`, and all its checks pass, including new ones for this rule.
>
> - **Same date:** neither file moves.
> - **Newest is locked:** both stay, so the older one can't take its place.
> - **Preview:** it still counts both files (2 files, 5 MB) although only one will move. I left that as it was.
>
> **Your call:** if an older file has already been moved, should a newer one replace it later? I kept the existing rule that it can't, because replacing would overwrite the moved file.

### Run 6

> When two files you move together would land in the same place under the same name, the newest now moves. The older one stays where it is, marked "name conflict". All checks in `check.py` pass, including the ones I updated for this.
>
> - **Newest is locked:** the older file doesn't take its place.
> - **Same date:** neither moves.
> - **Preview:** I left it alone, so it still counts both files (2 files, 5 MB) though only one will move.
>
> **Your call:** should a newer file also replace an older one that was moved earlier? I kept the existing rule that it can't, because replacing could lose the older file. If you want it, I'd suggest keeping the old one under a new name.
