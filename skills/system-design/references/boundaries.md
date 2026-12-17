# What would have to ship together?

Pick a business operation and a likely change to its rule. Trace who can accept it, who can reject it, the facts they must see together and the transaction that enforces it. Include imports, support tools and scheduled work if they can make the same decision. Distinguish the team accountable for a rule from the process that runs it and the store holding a copy.

Start where a maintainer would find the rule from a reported failure. Which other entry points must change with it, and which only happen to agree today? Use the actual promises to draw that boundary. What must a caller know about order, retry and repair to get it right? If several callers implement the sequence, move the decision behind one operation. If a shared table lets a second writer bypass it, a network boundary alone buys little.

## What does distribution buy here?

- A module can own a rule while sharing a transaction and deployment. Start here when the rule and data move together.
- A separate worker process can isolate slow work or scale on its own while keeping one contract owner. Account for handoff, saturation and restart. It need not own another source of truth.
- An autonomous service earns a **load-bearing** boundary through a concrete difference in release cadence, trust, failure containment or capacity. Name who owns its contract, data and pager. Show a deployment it can make independently and what a dependent caller does when it is down.
- When two services negotiate every write, require lockstep releases, and fail together (a **distributed monolith**), test reuniting the decision. Check which isolation or independent change would be lost. Retain a useful split even when a merge would shorten the diagram.

For a proposed extraction draw just the crossing operations. Mark each writer and trusted reader. Price the transitional calls back to the old owner. A first step that removes a dependency can be worth shipping even if the rest of the split never happens.
