# Three sessions, two times and one missing value

A coach reads a summary of three invented sessions. The average recorded time to target is 30 seconds. The coach writes, “On average, the three attempts took 30 seconds.” Which word would you challenge?

## Rebuild the figures in ten minutes

Start with the [synthetic records](docs/demo/README.md). Cover the last column until you have calculated it. The ratings in a row are the same for all four items.

| Session | Starting code | Seconds | Rating | Running mean of session ratings |
|---|---|---:|---:|---:|
| A | alertness | 20 | 3 | 3.0 |
| B | fever | 40 | 4 | 3.5 |
| C | alertness | missing | 5 | 4.0 |

The time calculation uses two records. The start-code proportion uses three, of which two carry the alertness code. The final rolling index here averages three session scores. These are three different questions about the same file.

From the repository root run `python scripts/readme_demo.py --check` using Python 3.10 or later. Inspect the [recorded output](docs/demo/output.json). The labels describe the fixture. The exercise supplies no evidence that the index measures a psychological trait.

## Make one change

On paper, suppose C actually took 90 seconds. What is the revised time average? What would a spreadsheet report if it replaced the original missing value by zero instead? Does either change affect the starting codes or ratings? Rewrite the coach’s sentence and name one question the file cannot answer.

<details>
<summary>Check the figures and the interpretation</summary>

With 90 seconds the mean is 150 ÷ 3 = 50 seconds. With zero it is 60 ÷ 3 = 20 seconds. The other two metrics stay at 2/3 and 4.0. The original sentence could read “Two of the three sessions have a recorded time. Those two times average 30 seconds.” We cannot infer why the third value was absent, or whether missingness favours short or long attempts.

Give one point each for the two recalculations, identifying the unchanged metrics, reporting the correct denominator and explaining the uncertainty. Discuss which disclosure would help the next reader most.

</details>

Keep the exercise fictional. See the [data boundary](DATA_BOUNDARY.md) before handling any records elsewhere.
