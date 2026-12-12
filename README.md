# Morrell Claude plugin

Skills for the Morrell Strategy team. First skill: `/morrell:edit-review`, a QC of a final edit from a Frame.io link before it goes to the client. Claude checks the maths, every number and graph, on-screen text and the edit checklists, and lists what a person still has to watch. It does not replace the edit review.

- Claude (claude.ai or desktop app): Customize > Plugins > Add > Upload plugin, pick `morrell-plugin.zip`.
- Claude Code: `claude plugin marketplace add <this folder or its GitHub repo>` then `claude plugin install morrell@morrell-strategy`.
