# Provider Control — minimum public analysis bootstrap

This repository is the **public analysis lane** for the Provider Control minimum infrastructure. It must not contain private trusted-source code, credentials, production handoff state, private test fixtures, or material requiring the private repository.

The first workflow is a **manual, public-only CodeQL bootstrap canary** with synthetic Python source and exact SHA-pinned GitHub Actions, on a GitHub-hosted Windows runner. Its purpose is to qualify GitHub's hosted CodeQL capability, not to qualify the Provider Control project or grant any deployment authority.

The trusted-source repository, Stage2742 plan adoption, independent PRIMARY/IDENTICAL qualification, and MINIMUM_READY remain separately gated. Do not promote a successful synthetic canary to project admission.
