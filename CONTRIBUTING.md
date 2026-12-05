# Contributing

SEGD is an open-source project released under the MIT License.
By submitting a contribution, you confirm that you have the right to contribute the material and agree that it may be distributed under the repository's [LICENSE](LICENSE).
You retain copyright in your original contribution; you are not asked to assign your ownership to the project.
Do not submit confidential code, unlicensed third-party material, or assets that you cannot redistribute.

Use the project name and logo consistently. Contribution approval does not grant trademark rights in SEGD or the SEGD logo.

## Setup

```bash
python -m pip install -e .
python -m pytest
```

## Development checks

```bash
segd check examples/snake/main.segd
segd build examples/snake/main.segd -o build/snake
```

## Contributions

- Add focused tests for compiler or runtime behavior.
- Keep syntax beginner-friendly and natural.
- Update [LANGUAGE.md](LANGUAGE.md) and the docs for implemented features.
- Do not publish releases or credentials without maintainer approval.
