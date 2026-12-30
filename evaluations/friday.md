# Friday handoff pilot

One manual comparison in two fresh sessions, one with discover-workflow and create-sop, the other without them. Both received the same reported 20-ticket process described in [the example](../examples/friday.md). No live tools or client records were used for billing.

| Observation | Baseline | With skills |
| --- | --- | --- |
| Work and response times | 60 minutes and 2 hours | Same, with uncertainty about batching |
| Existing invoice | Record ID and stop | Same |
| Failed search | No explicit recovery | Preserve ticket and ID, retry lookup before referral |
| Unknowns | Identified missing responsibilities | Also identified missing evidence and record location |

Keep failed lookup as a regression case. A temporary error must never be treated as proof of no invoice. This single unblinded comparison tests the pair together. It cannot establish a general improvement or justify deployment.
