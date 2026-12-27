# Maintenance and verification

NeuralForge Atlas is designed to grow without changing its branding. The README and CSV describe the current snapshot; the banner has no hard-coded resource total.

## Add or correct resources

1. Verify the actual canonical GitHub URL, numeric repository ID, visibility and archive status via public GitHub repository metadata.
2. Check the ID and lowercase URL against the CSV; avoid duplicate aliases and forks.
3. Assign one primary learning category and a level. Write a concise independent description of the learning value.
4. Update the CSV and README together. Adjust category counts, total and numbering for the current snapshot.
5. Run `python3 validate.py` and review the change before committing.
6. Add a dated note to [CHANGELOG.md](CHANGELOG.md) for substantial releases or dataset corrections.

## Privacy, safety and cost

Do not add private repositories, credentials, referral links or sensitive information. Follow GitHub API rate limits and use public, unauthenticated read-only metadata access when practical. Some publicly linked projects may rely on paid APIs, restrictive model licenses or external infrastructure. Do not treat inclusion as an endorsement; assess these requirements before running third-party code.

## Quality over count

Prioritize useful primary documentation, educational courses, runnable examples, reproducible research and tools that teach transferable skills. Remove clearly dead, spam or duplicate entries; preserve useful historic resources with proper context. Never bulk copy someone else's curated list. The CSV's verification timestamp is a snapshot, not a claim of continuous availability.

