# Local validation

Source revision independently reviewed: `3c8cb0ecd68b58e9ed85968b513d307f65d8a157`. The release staging tree preserves its implementation and test files. All examples are synthetic.

- Python 3.12.16: 22/22 unit tests passed in a clean archived checkout.
- Executable acceptance evaluator exited 0. Independent review additionally checked 2,000 deterministic rational-arithmetic scenarios.
- Independent QA and product review accepted **only the documented local prototype scope**.
- Packaging smoke was independently exercised using locally available build dependencies. Hosted CI and package registries remain unverified.

Reproduce:

```sh
python -m pip install .
python -m unittest discover -s tests -v
python evals/run.py
wire-preflight --help
```

The original builder evidence and QA handoff in this repository are historical. A pre-review pending status there is not evidence of a current failure. No production or real-world service assurance is claimed.
