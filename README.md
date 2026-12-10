# narvy-action

Security scan of Android and iOS apps (APK, AAB, IPA or source) and web/backend
source with [narvy-cli](https://github.com/Narvy-Cyber/narvy-cli). Results go to
GitHub code scanning. The scan runs on the runner: your code is not sent anywhere.

## Usage

```yaml
name: Narvy
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read
  security-events: write   # SARIF upload to code scanning

jobs:
  narvy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: Narvy-Cyber/narvy-action@v1
```

Scan a built APK:

```yaml
      - run: ./gradlew assembleRelease
      - uses: Narvy-Cyber/narvy-action@v1
        with:
          path: app/build/outputs/apk/release/app-release-unsigned.apk
          category: narvy-apk
```

Report only, never fail the job:

```yaml
      - uses: Narvy-Cyber/narvy-action@v1
        with:
          fail-on: ""
```

Full workflow: [`examples/narvy.yml`](examples/narvy.yml).

## Inputs

| Input | Default | Meaning |
|---|---|---|
| `version` | `1.3.14` | narvy-cli version installed from PyPI |
| `path` | `.` | Source folder, or `.apk` / `.aab` / `.ipa` file |
| `fail-on` | `high` | `critical`, `high`, `medium`, `low` or `any`; empty = never fail on findings |
| `sarif-file` | `narvy-results.sarif` | Where the SARIF report is written |
| `upload-sarif` | `true` | Upload the report to code scanning (needs `security-events: write`) |
| `category` | `narvy` | Code scanning category, to tell several runs apart |
| `cache-vulndb` | `true` | Keep the vulnerability database in the Actions cache |
| `python-version` | `3.12` | Python used to run narvy-cli (3.10 or later) |
| `args` | | Extra arguments for `narvy scan`, for example `--sbom sbom.json` |

## Outputs

| Output | Meaning |
|---|---|
| `sarif-file` | Path of the SARIF report |
| `findings` | Number of results in the report |
| `exit-code` | Exit code of `narvy scan` |

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Nothing at or above `fail-on` |
| 1 | At least one finding at or above `fail-on` |
| 2 | Nothing reached `fail-on`, but part of the scan did not run: the result is not certified clean |
| 3 | The target is not usable (path not found, unsupported project) |
| 4 | The scan failed |

Any code other than 0 fails the job.

## Notes

- The SARIF report is uploaded before the gate runs, so the Security tab is
  filled even when the job fails.
- Pull requests from forks get a read-only token and GitHub refuses the SARIF
  upload. Set `upload-sarif: "false"` for those runs.
- Code in `test/` or `tests/` folders is treated as test code and not reported.
- The action sets the job's default Python to `python-version`.

## License

Apache 2.0, see [LICENSE](LICENSE).
