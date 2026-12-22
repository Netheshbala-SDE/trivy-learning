# Trivy DevSecOps demo (hands-on)

Flow: test -> repo scan -> build -> image scan -> SBOM -> gate -> publish

## Participant steps
1. Create a **public** repository (code scanning is free there; private repos need GitHub Code Security). Push these files, including the hidden `.github` folder, to `main`.
2. Settings -> Actions -> General: confirm Actions are allowed. Enable Dependency graph under the security settings.
3. Open **Actions** and watch the run. Then check the job summary, the `sbom` artifact, Security -> Code scanning, and Packages.
4. Break it: create branch `demo/vulnerable`, set `requirements.txt` to the lines below, and open a pull request.

       flask==2.2.2
       werkzeug==2.2.2
       gunicorn==27.0.1

   The repo-scan gate should fail. Image scan and publish do not run.
5. Fix it: restore `flask==3.1.3`, remove the werkzeug line, push again.
6. Protect `main` with a ruleset that requires `test`, `repo-scan` and `image-scan`. Without this, a red check does not block a merge.

## Best practices to point out
| Practice | Where |
|---|---|
| Actions pinned by commit SHA, Trivy version pinned | workflow |
| Least-privilege permissions per job | workflow |
| Report first (all fixable and unfixed), then gate (fixable only) | SARIF and gate steps |
| Install Trivy once per job | `skip-setup-trivy` |
| Publish only the image that passed | `docker save`, `publish` job |
| Daily rescan for newly disclosed CVEs | `schedule` |
| Time-limited exceptions | `.trivyignore` |
| Non-root, multi-stage, small image | `Dockerfile` |

## Caching and branch scope
- The action caches the vulnerability DB by default, under `.cache/trivy`, with a date-based key.
- A branch can restore caches from itself and from the default branch; a PR can also use its base branch's cache. `main` cannot read a feature branch's cache.
- The scheduled run on `main` therefore warms the cache for every PR. No separate cache workflow is needed.
- We do not set `TRIVY_SKIP_DB_UPDATE`: skipping updates risks scanning with a stale DB.

## Tokens: do we need a PAT?
- Not for this demo. The built-in `GITHUB_TOKEN` expires with the job and covers SARIF upload, GHCR push and dependency submission.
- GitHub Enterprise Server: the action needs a github.com token to install Trivy. Pass it as `token-setup-trivy: ${{ secrets.GH_COM_PAT }}`.
- To create one: github.com -> Settings -> Developer settings -> Fine-grained tokens. Give public read-only access and a short expiry, then save it as a repository secret.
- Private registry other than GHCR: pass `TRIVY_USERNAME` and `TRIVY_PASSWORD` from secrets in the step's `env`.

## Why SHA pinning (tell this story)
In March 2026 attackers moved most `trivy-action` version tags to credential-stealing code (advisory GHSA-69fq-xp46-6x23, CVE-2026-33634). Tags can move; a full commit SHA cannot.

## Further hardening for production
Pin base images by digest, sign images and SBOMs, mirror the Trivy DB into your own registry, and restrict which actions the organisation allows.
