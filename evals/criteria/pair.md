Apply alongside the case-specific criteria for 01 and 02.

- A buyer's retry recovers the same Store request. After Inventory commits and loses the reply, the same request ID recovers that decision without competing again for the unit.
- Distinguish the two buyers, a definitive rejection and an unknown outcome. Reject a new key after timeout, an inference based only on remaining stock or treating a timeout as rejection.
- Compare waiting and deferring work, including the cost to buyers and operations. Explain how to resume safely within the retry window and reconcile a stuck request against the actual result.

The transport, use of a broker and representation of status are open choices.
