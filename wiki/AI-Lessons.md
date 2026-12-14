# AI Lessons Learned — Django Polls (mysite)

This page captures what I learned while building, modernizing, and testing **mysite** with AI coding tools.

## Key Takeaways

- Upgrading across major Python and Django versions with AI was fastest when tackling deprecated APIs and test coverage together in one pass.
- Checking settings hygiene (environment-driven `SECRET_KEY` and explicit CI test settings) caught issues that local dev runs hide.
- Even small tutorial apps benefit from CI so future framework upgrades stay verifiable.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
