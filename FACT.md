# Fact sheet (excluded from DataHub sync)

Run `python3 scripts/facts.py` to print these again. Retrieved 23 December 2026. From the ONS article of 17 November 2026, not from the data: second in the G7 since 1997, hours per job 12.1% below the 1997 average, plans for March 2027, "official statistics in development". Hours worked a week in July to September 2026: 992 million on the new measure, 1,102 million on the old (ONS figure 3).

When refreshing: chart 1's old line stops at 2026 Q3, and chart 2's trend uses fixed 1997 and 2007 values, so change both views if the ONS revises them.

```
119 quarters to 2026 Q3 | 29 years to 2025
output_per_hour {'1997': '69.4', '2007': '86.2', '2009': '85.0', '2019': '96.4', '2020': '104.1', '2025': '102.2'} | since 1997 Q1 51.8 % | latest against 2019 8.8 % | growth a year 1997-2007 2.19 2007-2019 0.94 2007-2025 0.95 2019-2025 0.98
output_per_hour_old_measure {'1997': '74.6', '2007': '92.2', '2009': '90.5', '2019': '97.4', '2020': '98.8', '2025': '99.9'} | since 1997 Q1 36.4 % | latest against 2019 3.4 % | growth a year 1997-2007 2.14 2007-2019 0.46 2007-2025 0.45 2019-2025 0.42
pre-2008 trend in 2025 127.3 | above actual by 24.6 %
growth on a year earlier {'2024 Q1': '0.3', '2024 Q2': '0.2', '2024 Q3': '-1.8', '2024 Q4': '1.0', '2025 Q1': '1.9', '2025 Q2': '1.2', '2025 Q3': '4.1', '2025 Q4': '1.6', '2026 Q1': '1.5', '2026 Q2': '1.7', '2026 Q3': '2.5'} | by year {'1997': '', '1998': '3.6', '1999': '2.8', '2000': '3.0', '2001': '1.2', '2002': '2.0', '2003': '2.2', '2004': '1.0', '2005': '2.6', '2006': '1.1', '2007': '2.5', '2008': '0.2', '2009': '-1.5', '2010': '3.7', '2011': '1.6', '2012': '0.6', '2013': '0.7', '2014': '-0.1', '2015': '-0.1', '2016': '0.8', '2017': '3.3', '2018': '1.6', '2019': '0.5', '2020': '8.0', '2021': '-2.1', '2022': '-0.9', '2023': '-0.9', '2024': '-0.1', '2025': '2.2'}
quarterly 2019-2021 {'2019 Q1': '95.8', '2019 Q2': '96.0', '2019 Q3': '96.5', '2019 Q4': '97.5', '2020 Q1': '102.2', '2020 Q2': '101.1', '2020 Q3': '109.1', '2020 Q4': '104.1', '2021 Q1': '100.7', '2021 Q2': '103.4', '2021 Q3': '101.9', '2021 Q4': '101.6'}
highest quarters [(109.1, '2020 Q3'), (104.9, '2026 Q3'), (104.1, '2020 Q4'), (103.6, '2026 Q2')]
per worker and per job, latest against 2019 {'output_per_worker': 5.7, 'output_per_job': 4.6, 'hours_worked': -0.9} | per worker 2020 90.0 2019 98.1
largest gap between the article's new measure and the PRDY series 0.10000000000000853
old measure: growth by year 2020-2025 {'2020': 1.4, '2021': 1.4, '2022': 0.7, '2023': -0.1, '2024': -0.8, '2025': -0.1} | 2026 Q3 on a year earlier 0.7
gap in 2025 if the pace of 1997-2007 had carried on 24.6 %
gap in 2025 if the pace of 1997-2008 had carried on 18.6 %
gap in 2025 if the pace of 2000-2007 had carried on 16.2 %
```
