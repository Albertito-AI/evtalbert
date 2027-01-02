# EVT-Albert · Reproducibility exercise

**One session has incomplete attempts. What belongs in the success rate?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/evtalbert/tree/d2b78ad361e6227e1ba2d80b3711919f23361d65). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Count completed and incomplete attempts separately, fix the observation window and compare the result with a hand-counted example.

**Boundary of the conclusion**
Do not reclassify incomplete attempts to improve the rate.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/evtalbert/blob/d2b78ad361e6227e1ba2d80b3711919f23361d65/README.md)
- [DATA_BOUNDARY.md](https://github.com/Albertito-AI/evtalbert/blob/d2b78ad361e6227e1ba2d80b3711919f23361d65/DATA_BOUNDARY.md)
- [docs/ethics.md](https://github.com/Albertito-AI/evtalbert/blob/d2b78ad361e6227e1ba2d80b3711919f23361d65/docs/ethics.md)
- [docs/SOURCE_MIGRATION.md](https://github.com/Albertito-AI/evtalbert/blob/d2b78ad361e6227e1ba2d80b3711919f23361d65/docs/SOURCE_MIGRATION.md)

## Compare the workflow

Summarise synthetic sessions with missing target times and calculate seven-session running means including partial windows.

Use [pandas rolling](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.rolling.html) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Paired time averages, rolling means and explicit handling of all-missing times.
- **Scope** Only observed target times enter the mean. The synthetic volition fields are complete.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
19e7ca4ffc3f9457017de3b163f3594b9d47cc3ff0589e4104cfbe7344cdee46  README.md
b9ef70caa8b0ab6eaa89f0844c247970f618deb128bb095b31196ea23185ec1f  DATA_BOUNDARY.md
04ecb4afecdb88b5f676a13fa54eda8c5603c695963a527b7d8364b8c1bdee3f  docs/ethics.md
bf6353b80ed00164cca74992ecd69f20e84f8cd1540e60ea298b059ce3609aad  docs/SOURCE_MIGRATION.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
