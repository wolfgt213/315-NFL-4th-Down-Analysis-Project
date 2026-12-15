# 315-NFL-4th-Down-Analysis-Project

## 1. Team Information
**Team Name: NFL Data Analysts** 

**Contributors:**
- Grant Wolf
- CJ Persico
- Logan Eldredge

PDF of slides
[annotated-ENGR 315_ 4th Down Analysis (3).pdf](https://github.com/user-attachments/files/36359788/annotated-ENGR.315_.4th.Down.Analysis.3.pdf)

PDF of Proposal
[annotated-Computations%20Project%20Proposal%20Submission.pdf](https://github.com/user-attachments/files/36360135/annotated-Computations.20Project.20Proposal.20Submission.pdf)

## 2. Objective and Motivation
### Objective
Our objective is to identify how specific factors such as distance, location on field, and home field advantage impact how teams perform on fourth downs.

### Motivation
Our motivation comes from our shared passion for the game of football. In recent years, statistics has become a focalpoint for in game decision making, and as a team we wanted the task of analyzing game data in a way that gives us a better idea of what will happen as certain factors change. 

## 3. Dataset Description

**Dataset Name:** NFLverse

**Source:** [https://nflverse.nflverse.com/](https://github.com/nflverse/nflverse/)

**Data Format:** CVS File

**Description:** Large set of packages of data from the National Football League that include play-by-play data back to 1999, season simulations, 4th down analysis, 

**Data Preparation:**

Our dataset required some preparation due to the large file size. This preparation consisted of cutting down on unused data such at time in game, date of game, etc. 

## 4. Research Questions and Expected Answers

### Question 1: 
- **Question:** How does the number of yards needed for a fourth down conversion affect the probability of having a successful fourth down conversion?
- **Expected Answer:** We will plot distance needed for conversion on the x-axis (units of yards) against successful fourth down conversion probability on the y-axis (as a percentage). We will use data fitting to analyze this relationship. We generally expect the conversion success rate to increase as yards needed to convert decreases. We will calculate 95% confidence intervals for successful fourth down conversions at different distances to convert. Maybe 5: ("4th and Inches" (<1 yard), "4th and Short" (1-<3 yards), "4th and Medium" (3-<7 yards), "4th and Long" (7-<15 yards), and "4th and Forever" (>15 yards).
- **Potential Benefit:** This can help us determine that if you are closer to the yard to gain, that your chances of obtaining a new set of downs increases.

### Question 2: 
- **Question:** How does field position affect the probability of having a successful fourth down conversion?
- **Expected Answer:** We will plot distance to the goal line on the x-axis (units of yards) against successful fourth down conversion probability on the y-axis (as a percentage). We will use data fitting to analyze this relationship. We hypothesize that the conversion success rate increases as distance to the goal line increases because the defense has more open field to defend. We will calculate 95% confidence intervals for successful fourth down conversions at different distance to the goal line. Maybe 10: (0-1 yards, 1-4 yards, 4-9 yards, 9-16 yards, 16-25 yards, 25-36 yards, 36-49 yards, 49-64 yards, 64-81 yards, 81-100 yards)
- **Potential Benefit:** This will help us determine if the position on the field truly influences the probability of a 4th down conversion due to the remainder of the field to go.

### Question 3: 
- **Question:** How does home field advantage affect the probability of having a successful fourth down conversion?
- **Expected Answer:** We will make a line graph. One line will represent home teams, while the other bar will represent away teams. The conversion rates will be broken up into 95% confidence intervals at each yard to go value (1-10, 11+). y-axis will be successful fourth down conversion rate (as a percentage). We expect the successful fourth down conversion rate to be greater for the teams with the home field advantage. Additionally, we will use a chi-squared test to determine if the home field advantage for fourth down conversion rate is statistically significant.
- **Potential Benefit:** This will help us determine if you're the home or away team influences the probability of a 4th down conversion.

## 5. Implementation Details: Methods, Metrics, Tools, and Plots

### Question 1: How does the number of yards needed for a fourth down conversion affect the probability of converting?
**Method:**
We used the NFLverse 2025-2026 season play-by-play dataset to analyze the applicable columns of yards needed to convert (ydstogo), successful fourth down conversions (fourth_down_converted), and failed fourth down conversions (fourth_down_failed). We filtered the dataset to only include fourth down attempts, then separated these based on the distance needed to convert. We individually analyzed the integer yards needed to convert for yards 1 through 10, and grouped all 11+ yard attempts. For each of these distances and for overall distances, we calculated 95% confidence intervals using the t-distribution and standard error of the mean. After some experimental analysis, we noticed that conversion probabilities generally followed a linear trend when 11+ yard attempts were excluded, so the linear best fit line was only applied to 1 through 10 yard attempts. We calculated the R-squared value to check the fitting of this linear trend. The program delivers the results as a graph, a table, and equations.

**Metrics:**
- Number of fourth down attempts for each chosen distance
- Number of successful fourth down attempts for each chosen distance
- Mean conversion rate for each chosen distance
- 95% confidence interval for each conversion rate mean
- Linear best fit equation for integer yards 1 through 10
- R-squared value for the linear best fit

**Python Tools and Packages:**
- Pandas for loading and filtering the dataset
- NumPy for calculations and the linear best fit
- SciPy for the t-distribution and standard error of the mean
- Matplotlib for plotting

**Visualization:**
We plotted the conversion rates on a graph. The x-axis is Distance needed to convert (yards). The y-axis is Fourth down conversion rate (%). Points are plotted for the mean rate of conversion for integer yard distances from 1 to 10, and one point for the mean of all 11+ yard attempts. Vertical lines represent each 95% confidence interval. The linear best fit applies to integer yards 1 through 10. A legend clarifies this. Additionally, the program produces a table with columns for Yards to Convert, Attempts, Conversion Rate (%), and 95% Confidence Interval. The rows include integer yards 1 through 10, 11+, and the total. Furthermore, the linear best fit equation is delivered with variables defined and an R-squared value.

**Interpretation:**
The results are delivered as a graph, a table, and equations in Section 8. Our interpretation, conclusions, limitations, and future work are discussed in Section 9. In general, as the distance needed to convert a fourth down increases, the probability of converting decreases. For example, 1 yard needed to convert a fourth down has a mean conversion probability of 66.23%, while 7 yards needed to convert a fourth down has a mean conversion probability of 36.84%.

### Question 2: How does field position affect the probability of having a successful fourth down conversion?
**Method:**
We will use the NFLverse 2025-2026 season play-by-play dataset to analyze the applicable columns including distance from the goal line (yardline_100), successful fourth down conversions (fourth_down_converted), and failed fourth down conversions (fourth_down_failed). Then we will calculate 95% confidence intervals at the various locations along the field. After inputting the data, we can use equations to find the appropriate data fitting method.

**Metrics:**
- Number of fourth downs attempted for each distance interval along the length of the field
- Number of successful fourth down attempts for each chosen distance interval
- Percentage of conversion success rate for each chosen distance interval
- 95% confidence interval for each conversion success rate

**Python Tools and Packages:**
- Pandas for data analysis
- NumPy for calculations
- SciPy for statistics
- Matplotlib for plotting

**Visualization:**
We will plot this data on a graph. The x-axis will be yards from the goal line. The y-axis will be conversion success rate (%). Error bars will indicate the 95% intervals of our chosen distance intervals. It will include an appropriate trendline.

**Interpretation:**
We expect that the further from the goal line, the higher the chance of a conversion due to the expanded area that the defense needs to cover, while the closer to the goal line, the harder it is to accomplish a conversion.

### Question 3: How does home field advantage affect the probability of having a successful fourth down conversion?
**Method:**
We will use the NFLverse 2025-2026 season play-by-play dataset to analyze the application columns including Possession (posteam), who the home team was (home_team), successful fourth down conversions (fourth_down_converted), and failed fourth down conversions (fourth_down_failed). We will then perform a Chi squared test to determine if the home field advantage for fourth down conversion rate is statistically significant,

**Metrics:**
- Who has possession of the ball
- Who the home team is
- Number of successful 4th down conversions
- Chi squared test to see if statistically significant 

**Python Tools and Packages:**
- Pandas for data analysis
- NumPy for calculations
- SciPy for statistics
- Matplotlib for plotting

**Visualization:**
A table containing general conversion rates, a graph with two lines depicting 95% confidience intervals for both home and away conversion rates at each given yardage along the x-axis.  The y-axis will be successful fourth down conversion rate (as a percentage).

**Interpretation:**
We expect that the successful fourth down conversion rate will be greater for the home team rather than the away team.

## 6. Project Structure
- `README.md` — Project description and documentation
- `play_by_play_2025.csv` — Dataset
- `src/` — Python source code
- `figures/` — Generated plots and visualizations
- `report/` — Final report materials
- `Question Work/Question_1.py` — Python file for answering Question 1
- `Question Work/Question_2.py` — Python file for answering Question 2
- `Question Work/Question_3.py` — Python file for answering Question 3

**How to Run the Program and Reproduce the Results for Question 1**
1. Clone or download the GitHub repository.
2. Open the repository in VSCode. Note that the program was designed in Python version 3.12.0 and has not been tested in other versions. Python packages pandas, numpy, scipy, and matplotlib must be installed.
3. Open the terminal in the Question Work folder and run Question_1.py.

## 7. Results: Answers to the Questions
Question 1: How does the number of yards needed for a fourth down conversion affect the probability of converting?
```
Yards to Convert    Attempts    Conversion Rate (%)     95% Confidence Interval       
1                   379         66.23                   61.44 to 71.01                
2                   136         62.5                    54.26 to 70.74                
3                   102         51.96                   42.1 to 61.82                 
4                   82          57.32                   46.38 to 68.25                
5                   50          50.0                    35.65 to 64.35                
6                   39          33.33                   17.85 to 48.81                
7                   19          36.84                   12.96 to 60.73                
8                   27          29.63                   11.22 to 48.04                
9                   11          9.09                    0 to 29.35                    
10                  32          31.25                   14.27 to 48.23                
11+                 58          24.14                   12.79 to 35.49                
Total               935         54.97                   51.78 to 58.17                

Linear best fit (1-10 yards)
y = -4.8565 x + 71.0615
    where x is distance needed to convert (yards)
    and y is conversion rate (%)
R-squared: 0.0573
```
<img width="640" height="480" alt="Question_1_graph" src="https://github.com/user-attachments/assets/0348b28c-9bbe-470e-8eb0-89806447cf27" />

Question 2: How does field position affect the probability of having a successful fourth down conversion?
```
Fourth Down Conversion Results:

distance_group  total_attempts  successful_conversions  success_percentage  lower_CI  upper_CI
           0-1              33                    16.0               48.48     32.50     64.78
           1-4              52                    35.0               67.31     53.76     78.48
           4-9              65                    35.0               53.85     41.85     65.41
          9-16              69                    39.0               56.52     44.79     67.57
         16-25              75                    42.0               56.00     44.75     66.67
         25-36             126                    62.0               49.21     40.63     57.83
         36-49             226                   122.0               53.98     47.47     60.36
         49-64             193                   108.0               55.96     48.91     62.78
         64-81              83                    47.0               56.63     45.91     66.76
        81-100              13                     8.0               61.54     35.52     82.29
```
<img width="1200" height="700" alt="Question 2 Response graph" src="https://github.com/user-attachments/assets/323ddd63-c84a-4d50-bf51-fdfda3face8b" />

Question 3: How does home field advantage affect the probability of having a successful fourth down conversion?

fourth_down_converted  0.0  1.0
is_home                        
False                  206  252
True                   215  262

Home conversion rate: 0.549266247379455
Away conversion rate: 0.5502183406113537

Chi-Square Statistic: 0.0
p-value: 1.0
Degrees of Freedom: 1

Result: Not Statistically Significant. Cannot say that Home Field Advantage impacts the conversion rate.
is_home        False  True 
ydstogo_group              
1                199    180
2                 56     80
3                 45     57
4                 33     49
5                 27     23
6                 23     16
7                 12      7
8                 12     15
9                  5      6
10                16     16
11                30     28

<img width="640" height="480" alt="LEE Fig 1" src="https://github.com/user-attachments/assets/8210741a-8c25-4a12-a821-bf2a99f8fda5" />


## 8. Conclusions
Question 1: How does the number of yards needed for a fourth down conversion affect the probability of converting?

**Interpretation and Key Findings:**
Our results show that as the number of yards needed for a fourth down conversion increases, the probability of converting generally decreases linearly for 1 through 10 yards to go. The conversion rate is 66.23% for 1 yard to go, while the conversion rate is 36.84% for 7 yards to go. The linear best fit equation of y = -4.8565x + 71.0615 supports this. The R-squared value of 0.0573 indicates that the linear model accounts for 5.73% of the variation in individual fourth down conversion outcomes. The 95% confidence intervals generally become wider for distances with fewer attempts, meaning there is more uncertainty due to the smaller sample sizes. The 11+ yard attempts were not included in this linear trend, and give an average 24.14% chance of converting.

**Conclusion:**
Our data analysis indicates that the number of yards needed to convert on a fourth down does effect the probability of converting. Generally, the shorter the distance, the more likely it is to convert. Individual attempts may vary.

**Limitations:**
This analysis is based on data from the 2025-2026 NFL season, so it may not perfectly align with the 2026-2027 NFL season. The sample size of fourth down attempts generally decreases with distance, so the statistical confidence generally becomes less confidence with distance. Other unaccounted for factors may effect these probabilities, including field position, team performance, home field advantage, etc.

**Future Work:**
Future analysis could analyze the current NFL season data instead. Grouping multiple NFL seasons would increase statistical confidence, but make the results less relevant. We will investigate the effect of field position and home field advantage on fourth down conversion rates.

Question 2: How does field position affect the probability of having a successful fourth down conversion?

**Interpretation and Key Findings:**
Our results show that the further away from the goal line the attempt is, the chance of a conversion generally goes up. The biggest jump in percentage occurs between to 0-1 interval and the 1-4 interval. This jump may be due to the increase of square yardage that the defense needs to cover increases between these 2 intervals. The linear best fit equation of y = 0.0326x + 54.8556 supports the upward trend of conversion for distance from the goal line. The confidence intervals decrease in size as distance from the goal line increases which provides a better understanding on if going for it will provide a successful conversion.

**Conclusion:**
Our data analysis indicates that the further from the goal line you are, the more likely you are to convert on fourth down, with our highest jump being between 0-1 and 1-4 yards from the goal line.

**Limitations:**
This analysis is based on data from the 2025-2026 NFL season, so it may not properly portray results for current seasons.

**Future Work:**
Future analysis could include the analysis on the current season, as well as seeing how different players or play styles affect the conversion rate.

Question 3: How does home field advantage impact the probability of converting on 4th down?

**Interpretation and Key Findings:**
Our results show that the impact of home field advantage on conversion rates had no statistical significants in our data. The general rates were within a tenth of a percent (54.9% and 55.0 % Home and Away, respectively). Our P value was 1.0, demonstrating there was truly no statistically significant connection. Additionally, we found no clear trends as distance of attempt varied. 

**Conclusion:**
From our Chi Test of Independence and our examination of the conversions over distances, we conclude that home field advantage does not have a statistically significant impact in 4th down conversion rates. 

**Limitations:**
This analysis is based on data from the 2025-2026 NFL season, so it may not perfectly align with present day NFL trends. The sample size of fourth down attempts generally decreases with distance, so the statistical confidence generally becomes less confidence with distance. Other unaccounted for factors may effect these probabilities, including game context (weather, situation, etc.), specifics regarding the stadium and fanbase, and variations in the efficiency offenses work with. 

**Future Work:**
My first focus for future work would be to find more data to narrow 95% confidence windows to a reasonable window (roughly 10%). Addition of systems to account for how good the offense attempting the 4th down is, how strong of home field advantage comes with specific stadiums, or how certain game situations change the probability of outcomes would greatly improve the applicability of our model. 

## 9. Actions That Need to Be Completed
- [x] Finalize the dataset and verify its quality.
- [x] Complete data cleaning and preparation.
- [x] Implement the analysis methods.
- [x] Calculate the selected metrics.
- [x] Generate and interpret visualizations.
- [x] Answer each research question.
- [x] Complete the final presentation and live demonstration.
- [x] Complete the final report and source code.

## 10. References and Source Files
- Dataset source and URL: NFLverse [https://nflverse.nflverse.com/](https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_2025.csv) 
- [Research papers, articles, or documentation]
- [Python library documentation]
- [Other relevant sources]

#11 Individual Reflections

Charles "CJ" Persico:

I answered Question 1, how do the yards needed to convert a fourth down affect the probability of converting? Generally, as yards needed to convert increase, the probability of converting decreases. This was the result we expected. One unexpected limitation was that these yards needed to convert were recorded in the dataset as integers, so we could not analyze 4th and inches. The 11+ yard attempts were not initially grouped separately. After seeing the initial plot, it was clear that editing the program to fit a linear best fit trendline to 1-10 yard attempts was appropriate. For each yard needed to convert, I found conversion rates and 95% confidence intervals. This was communicated in the graph and in a table in the terminal. Similarly, the linear equation and its R-squared value was communicated in the terminal. I was unfamiliar with the meaning of an R-squared value, and the 0.0573 result confused me. I now know that the trendline accounts for 5.73% of the variation, meaning that other factors such as the skill of the offensive or defensive team are important as well. Another limitation was the small sample size at longer distances, which generally resulted in 95% confidence intervals increasing as yards needed increased.

Grant Wolf:

For Question 2 which dealt with how 4th down conversion rates changed regarding distance from the goal line, I expected that the closer to the goal line you were, the higher chance of there being a successful 4th down conversion due to the closer position to the goal line. With the associated plot created from the Question 2 file, we can see that as distance from the goal line increased, the conversion rate also increased. However, the confidence interval increased with each distance interval, leading to more uncertainty and accuracy of the data. I was surprised by the relation between the distance to the goal line, and the conversion rate created a positive linear trendline. If I were to continue work on this project; I would perform more statistical tests such as p-value or a chi-squared test to see if our data holds up to our findings.

Logan Eldredge: 

I handled Question 3, which asked whether home field advantage affects fourth down conversion rate. I expected home teams to convert more often, but the rates were nearly identical: 54.9% at home and 55.0% away, with a chi-square p-value of 1.0. I was surprised the statistic came out as exactly 0.0 until I learned that SciPy applies a continuity correction to 2x2 tables, which drives it to zero when the difference is that small. I also learned that a null result takes as much care to explain as a positive one. A p-value of 1.0 doesn't prove home field advantage doesn't exist, only that we found no evidence of it in our data. An example of something I learned comes from building the `is_home` variable and defining an attempt as a converted or failed. This showed me how much of analysis is deciding what counts as an observation. I never realized just how much data could be collected in such a simple true/false format. I also saw how sample size limits conclusions. With roughly 460 attempts per group, our confidence intervals were too wide to detect anything but a large home field effect. In the future, I would use multiple seasons of data to tighten the confidence intervals and account for factors we left out, like offense quality, stadium, and game situation. I would also settle the definition of an attempt and the confidence interval method at the start so the code and write-up stayed consistent.


