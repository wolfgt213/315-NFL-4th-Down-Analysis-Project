## import pd for data analysis, np for number arrays and calculations,
## scipy.stats' t for t distribution in confidence intervals
## & sem for standard error of the mean, & plt for graphing
import pandas as pd
import numpy as np
from scipy.stats import t, sem
import matplotlib.pyplot as plt

## print(...) our Question 1 in the terminal then skip a line
print("Question 1: How does the number of yards needed for a fourth down conversion affect the probability of converting?")
print()

# this program is intended to be run from the Question Work folder
## path is our variable for our relative path to the csv data file
# ../ goes up one folder
path = "../play_by_play_2025.csv"

## data is our variable for our stored csv data in pd DataFrame format
# pd.read_csv achieves this using our path
data = pd.read_csv(path)

# if the csv's column fourth_down_converted = 1 then a 4th down was converted
# if the csv's column fourth_down_failed = 1 then a 4th down was attempted unsucessfully
# if both of those csv columns = 0 then a 4th down was not attempted
## attempts is our variable for the csv rows containing 4th down attempts as a pd DataFrame
# data["fourth_down_converted"] selects that column
# == 1 checks that value, for each row
# & means both must be true, for each row
# | means either must be true, for each row
# data[...] around everything returns the rows where the conditions are True
attempts = data[
    ((data["fourth_down_converted"] == 1) & (data["fourth_down_failed"] == 0)) |
    ((data["fourth_down_converted"] == 0) & (data["fourth_down_failed"] == 1))
]

## total_attempts is our variable for storing the total number of 4th attempts
# len(attempts) counts the rows in attempts
total_attempts = len(attempts)

## converted is our variable for storing converted 4th down attempts
# recall that fourth_down_converted = 1 means converted
# these functions were explained previously, 2 "paragraphs" above this one
converted = attempts[attempts["fourth_down_converted"] == 1]

## total_converted is our variable for storing total number of converted 4th down attempts
# len(...) counts the rows
total_converted = len(converted)

## total_rate is our variable for the total rate of 4th conversions (%) as a number
total_rate = (total_converted / total_attempts) * 100

# = [] makes an empty list. these are for the graph
## x_graph is distance for conversion (yards)
## y_graph is conversion rate (%)
## x_ci_graph is for the x position of vertical confidence intervals
## y_ci_min_graph is the for min y position of vertical confidence intervals
## y_ci_max_graph is for the max y position of vertical confidence intervals
x_graph = []
y_graph = []
x_ci_graph = []
y_ci_min_graph = []
y_ci_max_graph = []

## printing the result as a table into the terminal with column headers of
## Yards to Convert, Attempts, Conversion Rate (%), & 95% Confidence Interval'
# f"{...} are formatted strings for editing the display of the string
# '...' is the string (text)
# :< aligns text to the left
# :[number] gives the minimum width of that column (column headers are the limiting factors)
print(
    f"{'Yards to Convert':<20}"
    f"{'Attempts':<12}"
    f"{'Conversion Rate (%)':<24}"
    f"{'95% Confidence Interval':<30}"
)

## integer_yards_loop is our variable in this loop for 1, 2, ..., or 10 yards needed to convert
## for ... in ... begins the loop
# range([first included integer], [first excluded integer]) makes those yards of interest
for integer_yards_loop in range(1, 11):

    # ydstogo is the csv column for yards to go (for a conversion)
    # recall that attempts["ydstogo"] selects the 4th down attempts in that csv column
    # recall that attempts[...] around everything returns the rows of the csv instead of T/F
    # == integer_yards_loop checks that value, for each row, for each loop
    ## integer_yard_rows is our pd DataFrame for the loop for applicable csv rows
    ## of the integer_yards_loop to convert (e.g., 1) going thru the loop
    integer_yard_rows = attempts[attempts["ydstogo"] == integer_yards_loop]

    ## n_integer_yards is the number of attempts for this loop
    # len(...) gives the count
    n_integer_yards = len(integer_yard_rows)

    ## integer_yard_converted is our pd DataFrame for the converted attempts of this loop
    # recall that fourth_down_converted = 1 means converted
    integer_yard_converted = integer_yard_rows[
        integer_yard_rows["fourth_down_converted"] == 1
    ]

    ## n_converted_integer_yards is our variable for the number of converted attempts in this loop
    # len(...) counts the rows
    n_converted_integer_yards = len(integer_yard_converted)

    ## conversion_rate_integer_yards is our variable for the conversion rate (%) of this loop
    conversion_rate_integer_yards = (n_converted_integer_yards / n_integer_yards) * 100

    ## adding this loop's yards and conversion rate to the graph lists
    # .append(...) adds the given value to the end of a list
    x_graph.append(integer_yards_loop)
    y_graph.append(conversion_rate_integer_yards)

    ## conversion_results_integer_yards is our variable for the conversion results of this loop
    # selecting this column gives a pd Series of 1's and 0's
    conversion_results_integer_yards = integer_yard_rows["fourth_down_converted"]

    ## mean_conversion_integer_yards is our variable for the mean of the conversion results
    # .mean() calculates the average of the values
    mean_conversion_integer_yards = conversion_results_integer_yards.mean()

    ## calculating the 95% confidence interval for this loop's conversion results
    ## ci_min_integer_yards and ci_max_integer_yards are our variables for the lower and upper limits
    # t.interval(...) calculates the confidence interval using the t distribution
    # confidence=0.95 specifies a 95% confidence interval
    # df=n_integer_yards - 1 specifies the degrees of freedom
    # loc=mean_conversion_integer_yards specifies the mean
    # scale=sem(...) specifies the standard error of the mean
    (ci_min_integer_yards, ci_max_integer_yards) = t.interval(
        confidence=0.95,
        df=n_integer_yards - 1,
        loc=mean_conversion_integer_yards,
        scale=sem(conversion_results_integer_yards)
    )

    ## converting the confidence interval limits to percentages from 0 to 100
    # max(0, ...) prevents the lower limit from being below 0
    # min(100, ...) prevents the upper limit from being above 100
    ci_min_integer_yards = max(0, ci_min_integer_yards * 100)
    ci_max_integer_yards = min(100, ci_max_integer_yards * 100)

    ## adding this loop's confidence interval positions to the graph lists
    x_ci_graph.append(integer_yards_loop)
    y_ci_min_graph.append(ci_min_integer_yards)
    y_ci_max_graph.append(ci_max_integer_yards)

    ## ci_table_integer_yards is our variable for displaying the confidence interval as in our table
    # round(..., 2) rounds the number to 2 decimal places
    # str(...) converts a number to text
    # + combines the text into one string
    ci_table_integer_yards = (
        str(round(ci_min_integer_yards, 2)) + " to " +
        str(round(ci_max_integer_yards, 2))
    )

    ## printing this loop's yards, attempts, conversion rate, and confidence interval
    print(
        f"{integer_yards_loop:<20}"
        f"{n_integer_yards:<12}"
        f"{round(conversion_rate_integer_yards, 2):<24}"
        f"{ci_table_integer_yards:<30}"
    )

## eleven_plus_rows is our pd DataFrame for 4th down attempts needing 11+ yards to convert
# >= means greater than or equal to
eleven_plus_rows = attempts[attempts["ydstogo"] >= 11]

## n_11_plus is the number of attempts needing 11+ yards
n_11_plus = len(eleven_plus_rows)

## eleven_plus_converted is our pd DataFrame for converted attempts in this group
eleven_plus_converted = eleven_plus_rows[
    eleven_plus_rows["fourth_down_converted"] == 1
]

## n_converted_11_plus is the number of converted attempts in this group
n_converted_11_plus = len(eleven_plus_converted)

## conversion_rate_11_plus is now the conversion rate (%) for the 11+ group
conversion_rate_11_plus = (n_converted_11_plus / n_11_plus) * 100

## mean_yards_11_plus is our variable for the mean yards needed in the 11+ group
mean_yards_11_plus = eleven_plus_rows["ydstogo"].mean()

## adding the 11+ group's mean yards and conversion rate to the graph lists
x_graph.append(mean_yards_11_plus)
y_graph.append(conversion_rate_11_plus)

## conversion_results_11_plus is now the conversion results of the 11+ group
conversion_results_11_plus = eleven_plus_rows["fourth_down_converted"]

## mean_conversion_11_plus is the mean of the 11+ conversion results
mean_conversion_11_plus = conversion_results_11_plus.mean()

## calculating the 95% confidence interval for the 11+ group
(ci_min_11_plus, ci_max_11_plus) = t.interval(
    confidence=0.95,
    df=n_11_plus - 1,
    loc=mean_conversion_11_plus,
    scale=sem(conversion_results_11_plus)
)

## converting the 11+ confidence interval limits to percentages from 0 to 100
ci_min_11_plus = max(0, ci_min_11_plus * 100)
ci_max_11_plus = min(100, ci_max_11_plus * 100)

## adding the 11+ confidence interval positions to the graph lists
x_ci_graph.append(mean_yards_11_plus)
y_ci_min_graph.append(ci_min_11_plus)
y_ci_max_graph.append(ci_max_11_plus)

## ci_table_11_plus is the text for the 11+ confidence interval
ci_table_11_plus = (
    str(round(ci_min_11_plus, 2)) + " to " +
    str(round(ci_max_11_plus, 2))
)

## printing the results for the 11+ group
print(
    f"{'11+':<20}"
    f"{n_11_plus:<12}"
    f"{round(conversion_rate_11_plus, 2):<24}"
    f"{ci_table_11_plus:<30}"
)

## total_conversion_results is our variable for all 4th down conversion results
total_conversion_results = attempts["fourth_down_converted"]

## total_mean_conversion is our variable for the mean of all conversion results
total_mean_conversion = total_conversion_results.mean()

## calculating the 95% confidence interval for all 4th down attempts
## ci_min_total and ci_max_total are our variables for its limits
(ci_min_total, ci_max_total) = t.interval(
    confidence=0.95,
    df=total_attempts - 1,
    loc=total_mean_conversion,
    scale=sem(total_conversion_results)
)

## converting the total confidence interval limits to percentages from 0 to 100
ci_min_total = max(0, ci_min_total * 100)
ci_max_total = min(100, ci_max_total * 100)

## ci_table_total is our variable for displaying the total confidence interval
ci_table_total = (
    str(round(ci_min_total, 2)) + " to " +
    str(round(ci_max_total, 2))
)

## printing the total attempts, conversion rate, and confidence interval
print(
    f"{'Total':<20}"
    f"{total_attempts:<12}"
    f"{round(total_rate, 2):<24}"
    f"{ci_table_total:<30}"
)

## integer_yard_rows_combo is our pd DataFrame for all attempts needing 1 thru 10 yards
# (unlike integer_yard_rows for the loop, this combines all)
# >= means greater than or equal to, <= means less than or equal to
integer_yard_rows_combo = attempts[
    (attempts["ydstogo"] >= 1) & (attempts["ydstogo"] <= 10)
]

## integer_yards_combo is our variable for the yards needed for each linear fit attempt
# .to_numpy() converts the pd Series into a NumPy array
integer_yards_combo = integer_yard_rows_combo["ydstogo"].to_numpy()

## conversion_percent_combo is our variable for conversion results as percentages
# multiplying the 1's and 0's by 100 makes them 100's and 0's
conversion_percent_combo = (
    integer_yard_rows_combo["fourth_down_converted"].to_numpy() * 100
)

## slope and intercept are our variables for the linear best fit equation
# np.polyfit(x values, y values, degree) calculates a polynomial best fit
# degree=1 makes the best fit a straight line
(slope, intercept) = np.polyfit(
    integer_yards_combo,
    conversion_percent_combo,
    1
)

## predicted_conversion is our variable for the predicted conversion percentages
# y = mx + b, where m is slope and b is intercept
predicted_conversion = slope * integer_yards_combo + intercept

## squared_difference_sum is our variable for the sum of squared differences
# between actual and predicted conversion percentages
# np.sum(...) adds the values
# ** 2 squares each difference
squared_difference_sum = np.sum(
    (conversion_percent_combo - predicted_conversion) ** 2
)

## squared_difference_total_sum is our variable for the sum of squared differences between actual conversion percentages and their mean
# np.mean(...) calculates the average
squared_difference_total_sum = np.sum(
    (conversion_percent_combo - np.mean(conversion_percent_combo)) ** 2
)

## r_squared is our variable for the R-squared value of the linear best fit
r_squared = 1 - (squared_difference_sum / squared_difference_total_sum)

## printing the linear best fit equation and its R-squared value
print()
print("Linear best fit (1-10 yards)")
print(
    "y =",
    round(slope, 4),
    "x",
    "+" if intercept >= 0 else "-",
    abs(round(intercept, 4))
)
# if ... else ... chooses + or - based on whether the intercept is nonnegative
# abs(...) gives the absolute value of the number
print("    where x is distance needed to convert (yards)")
print("    and y is conversion rate (%)")
print("R-squared:", round(r_squared, 4))

## x_fit is our variable for the x values used to draw the linear best fit
# np.linspace(...) makes evenly spaced numbers from start to stop
# num=100 specifies 100 numbers
x_fit = np.linspace(
    start=min(integer_yards_combo),
    stop=10,
    num=100
)

## y_fit is our variable for the y values of the linear best fit
y_fit = slope * x_fit + intercept

## plotting the linear best fit line on the graph
# plt.plot(x values, y values) draws a line
# label= specifies the name shown in the graph legend
plt.plot(
    x_fit,
    y_fit,
    label="Linear best fit (1-10 yards)"
)

## plotting the conversion rates for 1 thru 10 yards as points
# plt.scatter(...) makes a scatter plot
# [:-1] selects all values except the last one (the 11+ group)
plt.scatter(
    x_graph[:-1],
    y_graph[:-1],
    label="Mean conversion rate (1-10 yards)"
)

## plotting the 11+ group's mean yards and conversion rate as a point
# [mean_yards_11_plus] and [conversion_rate_11_plus] make lists containing one value each
plt.scatter(
    [mean_yards_11_plus],
    [conversion_rate_11_plus],
    label="Mean conversion rate (11+ yards)"
)

## ci_position is our variable for each confidence interval's position in the lists
# range(len(x_ci_graph)) makes the integers from 0 to the number of intervals minus 1
# [ci_position] selects the value at that position in the list
for ci_position in range(len(x_ci_graph)):

    ## plotting a vertical line from the lower to upper confidence interval limit
    # repeating x_ci_graph[ci_position] makes both ends have the same x position
    # color="black" makes the lines black
    # if ci_position == 0 else None adds the legend label only for the first line
    plt.plot(
        [x_ci_graph[ci_position], x_ci_graph[ci_position]],
        [y_ci_min_graph[ci_position], y_ci_max_graph[ci_position]],
        color="black",
        label="95% confidence intervals" if ci_position == 0 else None
    )

## this titles the graph Fourth Down Conversion Rate vs. Yards Needed to Convert
plt.title("Fourth Down Conversion Rate vs. Yards Needed to Convert")

## this labels the x-axis as Distance needed to convert (yards)
plt.xlabel("Distance needed to convert (yards)")

## this labels the y-axis as Fourth down conversion rate (%)
plt.ylabel("Fourth down conversion rate (%)")

## this sets the y limits of the graph from 0 to 100 (%)
plt.ylim(0, 100)

## this shows the legend
plt.legend()

## this opens the graph
plt.show()
