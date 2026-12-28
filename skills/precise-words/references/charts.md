# Charts and data visualization

## Chart types

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Slope chart | One line per item connecting its value at two points in time. | Show before and after | Make a slope chart of 2024 to 2026 spending by department. Highlight the two that fell. |
| Small multiples | A grid of the same chart, one per group, on a shared scale. | There are too many lines | Use small multiples: one panel per region, same y axis on every panel, the other regions in light gray. |
| Dot plot | One dot per value along a shared scale. | A cleaner bar chart | Use a dot plot sorted by value, with two dots per row for 2025 and 2026. |
| Heatmap | A grid of cells colored by value. | Show when it's busy | Make a heatmap: weekdays as rows, hours as columns, color for ticket volume. |
| Waterfall chart | Bars showing how each increase and decrease moves a total from start to end. | Explain the change in profit | Make a waterfall chart from last year's profit to this year's, one bar per driver. |

## Distributions and relationships

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Histogram | Bars counting how many values fall in each range. | Show the spread | Plot a histogram of order values in $25 bins and mark the median. |
| Box plot | The median, middle half and outliers of each group. | Compare the groups | Draw one box plot per clinic, sorted by median wait time, with the individual points overlaid. |
| Trend line | A line fitted through points to show their overall direction. | Are these related? | Make a scatter plot of spend against signups with a trend line. Label the three points farthest from it. |
| Log scale | An axis where equal distances represent equal ratios. | The small values disappear | Put the y axis on a log scale and say so in the axis title. |
| Error bars | Lines showing the uncertainty or spread around a value. | Show the uncertainty | Add error bars for the 95% confidence interval and state in the caption what they represent. |

## Scale and order

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Zero baseline | Bars start at zero, so their lengths match their values. | Don't make it misleading | Start the bars at a zero baseline. |
| Rank order | Items sorted by value. | It's hard to read | Put the bars in rank order, largest at the top. Keep "Other" last. |
| Indexed values | Every series set to 100 at the same starting date. | Compare their growth | Index every series to 100 in January 2024 and plot the change since then. |
| Moving average | The average of the last several periods, recalculated each period. | It's too jagged | Overlay a 7 day moving average. Show the daily values in light gray. |
| Shared axis | Two or more charts use the same scale. | Line these up | Stack the two charts on a shared x axis so the dates align. |

## Color and emphasis

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Sequential palette | One color running from light to dark for low to high. | Use better colors | Use a sequential blue palette, light for low values and dark for high ones. |
| Diverging palette | Two colors meeting at a neutral midpoint. | Show good and bad | Use a diverging palette centered on zero, with gray at the midpoint. |
| Accent color | One color reserved for the item that matters. | Make it stand out | Draw every state in gray and give Texas the accent color. |
| Colorblind safe palette | Colors that remain distinguishable with common color vision deficiencies. | Make it accessible | Use a colorblind safe palette and vary the line styles as well. |
| Data to ink ratio | The share of a chart's ink that shows data. | Make it cleaner | Raise the data to ink ratio: remove the border, the background fill and the extra gridlines. |

## Text on the chart

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Direct labels | Names placed next to the data instead of in a legend. | The legend is confusing | Remove the legend and use direct labels at the end of each line. |
| Takeaway title | A title that states the finding. | Write a better title | Write a takeaway title that states the finding and its number. |
| Annotation | A short note placed at a point on the chart. | Explain the spike | Annotate the March spike with its cause in under eight words. |
| Reference line | A line marking a target, average or limit. | Show the target | Add a dashed reference line at the 95% target and label it. |
| Source note | Small text stating where the data came from. | Make it credible | Add a source note: dataset, date pulled, sample size, exclusions. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Zero baseline | You are drawing a line chart of small changes. The rule applies to bars. |
| Log scale | The audience does not read them often and the exact gap matters. |
| Moving average | The spikes are the point of the chart. |
| Direct labels | The lines end close together and the labels would overlap. |
| Small multiples | The reader must compare exact values between groups at one moment. |
