# Friday billing handoff

Fictional input for a supervised walkthrough. Dispatch checks 20 tickets at three minutes each. Unsigned tickets go back to the technician. For signed work, Dispatch searches by job ID. Existing invoice IDs are recorded. Finance decides on unmatched jobs and takes two hours to respond.

1. Give the paragraph above to discover-workflow. Check for 60 minutes of active work, a separate wait and an unresolved path for failed searches.
2. Give the map to create-sop. Test a ticket with an existing invoice. The operator should record its ID and stop. A failed search is different from a successful search with no match.
3. Give the reviewed procedure to create-skill. Ask for a draft review checklist that accepts exported records. No system access is necessary.
4. Use evaluate-skill on a signed ticket, an unsigned ticket and an unavailable invoice export. Hold any version that treats a failed lookup as authority to bill.
5. Use business-retro to decide which rule generalizes. Keep local job identifiers and approver names in the business workspace.
