# Contributing

Thanks for helping. This project accepts issues and pull requests under the licence in `LICENSE`. [INPUT NEEDED: an open-source licence committed as LICENSE. Under a proprietary licence, replace this file with a short note that outside contributions are not accepted.]

## Before you start

- **Security issues:** never in public. Follow [SECURITY.md](SECURITY.md).
- **Bugs:** open an issue with the version, your OS and Python version, the command you ran, what you expected and what happened.
- **Features:** open an issue first so we can agree the scope before you write code. Read the README's "What it does not do" section: some limits are deliberate.
- **First contribution:** look for issues labelled `good first issue`. Comment on one to claim it.

## Development setup

```bash
git clone https://github.com/[INPUT NEEDED: GitHub owner]/<REPO>.git
cd <REPO>
python3 -m venv .venv && . .venv/bin/activate
<SETUP>
```

These are the same checks CI runs (`.github/workflows/ci.yml`).

## Pull request checklist

- [ ] One logical change per pull request.
- [ ] A test that fails before your change and passes after it. Bug fixes need a regression test.
- [ ] The commands under Development setup pass locally.
- [ ] No new runtime dependency without discussion in the issue first.
- [ ] User-visible change recorded under "Unreleased" in `CHANGELOG.md`.
- [ ] README and docs updated if behaviour or limits changed. Do not add claims the tests do not support.
- [ ] No secrets, real hostnames, customer data or personal data in code, tests, fixtures or screenshots.

## Commits

- Write the subject in the imperative, 72 characters or fewer: `Fix rotated-log cursor when inode changes`.
- **Sign off every commit** under the [Developer Certificate of Origin](https://developercertificate.org/): `git commit -s`. The sign-off states you have the right to submit the change under this project's licence.
- Signed commits (GPG or SSH) are preferred and required for maintainers.

## AI-assisted contributions

You may use AI coding tools. You are responsible for every line you submit: you must understand it, have run the tests, and have the right to license it. Say in the pull request description which parts were AI-assisted. Maintainers here use AI coding assistants too, and every such change is reviewed and approved by a maintainer before merge.

## Review

A maintainer aims to respond within 5 business days. We may ask for changes, split a pull request, or decline one that does not fit the project's scope. Merged contributors are credited in the release notes.

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Report conduct issues to [INPUT NEEDED: conduct mailbox you have tested, e.g. conduct@clearglassinc.com].
