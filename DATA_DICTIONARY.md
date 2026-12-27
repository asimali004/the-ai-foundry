# Resource index data dictionary

The source of truth is [resources.csv](resources.csv). Each row represents one distinct canonical GitHub repository; the README is the human-readable learning roadmap.

| Field | Definition |
|---|---|
| number | Sequential display index; may change as new entries are introduced |
| category | Primary learning path, one of the categories in the README |
| level | Editorial learning-level recommendation: Beginner, Intermediate or Advanced |
| repository | Canonical owner/repository display name |
| url | Canonical HTTPS GitHub repository URL |
| description | Original concise explanation of a resource's practical learning value |
| repository_id | GitHub's numeric repository identifier, used to identify aliases and renamed repositories |
| visibility | Verified repository visibility at the check date |
| archived | Whether GitHub indicated the repository was archived at check time |
| verified_utc_date | UTC calendar date on which the metadata was verified |
| verification_method | Public GitHub repository metadata or repository search used to verify this entry |
| last_push_utc | Last-push timestamp returned by the metadata, where available |
| stars_at_check | Public GitHub star count at the metadata snapshot |
| forks_at_check | Public GitHub fork count at the metadata snapshot |
| primary_language | GitHub-reported primary language, if supplied |
| license_spdx | GitHub-reported license identifier, if detected; NOASSERTION is not a license |
| metadata_checked_utc | UTC date of the star/fork and additional metadata snapshot |

### Missing values and limitations

Blank optional values are missing data, not zeros. Stars are not a quality score; a non-archived repository may still be inactive. A public repository is not a guarantee that all software has a free or permissive license. The CSV records repository metadata and an editorial learning recommendation, not a security audit or an installation test.

For changes, see [CONTRIBUTING.md](CONTRIBUTING.md) and [MAINTENANCE.md](MAINTENANCE.md).

