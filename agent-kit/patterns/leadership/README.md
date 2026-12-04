# Optional leadership layer

The four core roles (architect, executor, reviewer, retro) plus the tester and
the helper are enough for one person running a few agents. When many agents
run at once, someone has to decide what matters most, how to build it safely,
and whether it is getting built. This folder describes four leader roles for
that.

**These are docs, not agent files.** They live here, not in `agents/`, so
copying `agents/*.md` never overwrites your own agent files. To use one, copy
its text into your own agent file and edit it for your team.

| Role | Owns one question | Page |
|---|---|---|
| CEO | Why, and what is the goal? | `ceo.md` |
| COO | What, and in what order? | `coo.md` |
| CTO | How, and is it reliable? | `cto.md` |
| VP of Engineering | Is it getting built, and is the machine busy? | `vp.md` |

## Rules for the whole layer

- **The human owner decides what only a human may decide:** money, legal and
  customer-visible words, secrets, adding or dropping a feature, any release.
  Leaders bring one question at a time, with their own pick and the benefit
  and cost of each option.
- **Questions go up, work goes to its owner.** Questions go to the CEO. Work
  goes to the role that owns it, never to whoever is free.
- **One writer per file.** Only one live session per leader role, so two
  copies never write the same plan.
- **Every decision is written where the work is,** as a comment on the ticket,
  the same hour.
- **Stop on the second repeat.** When the same failure happens twice, the CTO
  fixes its cause before anyone tries a third time.
- **Plain English, short.** Answer first, about a dozen lines, one question
  at the end.
