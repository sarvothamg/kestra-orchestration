# Kestra Orchestration — Migration Review

Fail-closed Python dry run and declarative Kestra workflow. The YAML was parsed, but the workflow has not been executed within a Kestra instance.

## Run locally

Python 3.11+; standard library only.

```bash
python demo.py examples/fictional_input.json
python -m unittest discover -s tests -v
```

Fictional data only. This is a personal lab prototype, not a production integration. Extracted from the previously tested shared personal automation lab; see [source portfolio](https://github.com/sarvothamg/cloud-infrastructure-automation/tree/main/personal_ai_labs).

## Live workflow verification

The `Live Kestra Lab` GitHub Actions workflow starts a disposable local Kestra container with random credentials and loopback-only published port, then invokes `kestra/live_smoke.py`. Four actual execution states are checked: all gates pass, and each of the three evidence gates independently blocks the final review. No external infrastructure or migration is invoked. Runtime verification is pending CI; the original offline Python tests remain separate. The runtime job records the container image digest and removes its container at exit.
