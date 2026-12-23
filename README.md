The UK economy makes 52% more for each hour worked than it did at the start of 1997. That is on a new measure the Office for National Statistics (ONS) brought in in November 2026. The old measure said 36%. This dataset has both, by quarter and by year.

Updated quarterly, when the ONS publishes. The latest figures are for July to September 2026.

Output is everything the economy produces, after taking out price rises. Productivity here is that output divided by the hours people worked.

## What stands out

- **The new measure doubles the growth since the financial crisis.** From 2007 to 2025 output per hour grew by about 1% a year on the new measure and 0.5% on the old one. Up to 2007 the two roughly agree.
- **The slowdown is still there.** From 1997 to 2007 growth was 2.2% a year. Had that carried on, output per hour in 2025 would be about 25% higher than it is. Starting from other years gives a gap of 16% to 25%.
- **On the new measure, growth has picked up.** Output per hour was 2.5% higher in July to September 2026 than a year earlier, and 9% above its average for 2019. On the old one it was 0.7% higher than a year earlier and 3% above 2019.
- **From 2021 to 2024, output per hour fell or stood still each year on the new measure.** On the old one it rose in 2021 and 2022. Part of the fall is the fall back from 2020, when it jumped by 8% because hours fell faster than output in the pandemic.
- **The UK's growth since 1997 is second only to America's in the G7,** [the ONS says](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/labourproductivity/articles/ukproductivityintroduction/julytoseptember2026), though countries measure hours in different ways.

## Data

- `data/quarterly.csv`: output per hour, per worker and per job, and hours worked, for each quarter since January to March 1997.
- `data/yearly.csv`: the same by calendar year.

The figures are indexes: the average for 2024 is 100. They show change over time, not pounds an hour.

## Why the measures differ

Both use the same figures for output. They differ on hours. The old measure took hours straight from what people told the Labour Force Survey. The new one starts from usual hours, matches them to a survey of employers, and adjusts for holidays, sickness, furlough and overtime. Since about 2009 it has found fewer hours, and is now 10% below the old one. The ONS had also been using a payroll-based estimate, which isn't here.

## Caveats

- **The ONS calls these "official statistics in development",** and still revises them. It plans to publish only the new measure from March 2027.
- **The old measure isn't updated here.** It is a copy of the comparison the ONS published in November 2026, and stops at July to September 2026. Later changes to the new measure won't be matched in it. Its yearly figures are our averages of the four quarters.
- **Single quarters jump about.** Compare a quarter with the same one a year before, or use years.
- **Figures by industry are left out.** The ONS has them only on the old basis, and plans new ones for March 2027.
- **It says nothing about how the gains were shared.** Output per hour isn't pay.

## Source and licence

Source: Office for National Statistics, [Labour productivity](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/labourproductivity/datasets/labourproductivity) (dataset PRDY, released 17 November 2026) and [Labour productivity, UK: July to September 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/labourproductivity/articles/ukproductivityintroduction/julytoseptember2026) (figure 2, for the old measure), retrieved 23 December 2026.

Licence: contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The ONS doesn't endorse this version.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/uk-productivity/blob/main/.github/workflows/update.yml) checks the ONS twice in each month it is likely to publish. The build stops if a series is renamed, its base year changes or a quarter is missing.
