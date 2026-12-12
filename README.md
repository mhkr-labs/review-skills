# Review Skills

Claude skills for reviewing video edits. First skill: `/review-skills:edit-review`, a QC of a final edit from a Frame.io link before it goes to the client. Claude checks the maths, every number and graph, on-screen text and the edit checklists, and lists what a person still has to watch. It does not replace the edit review.

- Claude (claude.ai or desktop app): Customize > Plugins > Add > Add marketplace, paste this repo (owner/name), then add Review Skills.
- Claude Code: `claude plugin marketplace add <owner>/<repo>` then `claude plugin install review-skills@review-skills`.
