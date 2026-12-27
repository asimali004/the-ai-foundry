# Contributing to The AI Foundry

Thanks for helping learners discover genuinely useful AI engineering resources.

## Propose a repository

Open an issue if you want to suggest a resource, correct an existing entry, or report a broken link. Include:

- Canonical GitHub repository URL (owner/repository), not a fork or deep file link.
- One of the 16 learning categories and a recommended level: Beginner, Intermediate, or Advanced.
- A short original description of what a learner can study or build.
- Why the resource is useful and evidence that it is publicly accessible and not archived.

## Submit a pull request

1. Fork the repository and create a branch for the proposed change.
2. Check both the canonical URL and repository ID in resources.csv to avoid duplicate entries.
3. Add the resource in the appropriate category in resources.csv, renumber if necessary, then run python3 build_readme.py to regenerate the README.
4. Include the verification date (UTC) and method. Leave optional stars, forks, last-push, language and license fields blank when not independently checked.
5. Run python3 validate.py from the repository root. It compares the README and CSV, checks unique canonical URLs and IDs, and verifies category consistency.
6. Open a pull request explaining the resource and why it belongs in the learning path.

## Quality criteria

Prefer practical courses, clearly documented tools, reference implementations, research code with explanatory context, and projects that teach a transferable engineering skill. Older references may still be useful when their context is clear. Avoid forks, dead links, spam, duplicate aliases, unverifiable claims, and bulk copying from other lists. Write original descriptions and respect upstream licenses. Mention known costs or access constraints rather than promising free usage.

Respectful discussion and focused improvements are welcome.
