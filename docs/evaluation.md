# How the forecast was tested

The input contains 145,366 readings. The notebook sorts local clock labels, removes all eight rows with repeated timestamps and restores the hourly grid. This leaves 34 unavailable hours. Keeping gaps prevents a missing reading from silently shifting yesterday's comparison.

For each target hour, the model uses hour of day, weekday, month and demand 1, 24 and 168 clock hours earlier. Rows with missing targets or inputs are excluded from every method.

| Split | First target | Last target | Hours |
| --- | --- | --- | ---: |
| Train | 2002-01-08 01:00 | 2015-04-09 09:00 | 116,033 |
| Test | 2015-04-09 10:00 | 2018-08-03 00:00 | 29,055 |

Both forests use 40 trees, maximum depth 18, a minimum of five samples per leaf and seed 42.

## Largest miss

At 18:00 on January 5, 2018, the model predicted about 45,380 MW against 48,945 MW observed. The roughly 3,565 MW shortfall shows why the average error alone cannot describe performance at peaks. The notebook plots this interval for inspection.

[Return to results](../README.md)
