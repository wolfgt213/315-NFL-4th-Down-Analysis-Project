
## Question 3: How does home field advantage affect the probability of having a successful fourth down conversion?
import pandas as pd #used for data analysis
import numpy as np #Used for doing calculations/arrays
import matplotlib.pyplot as plt #For creating plots. 
from scipy.stats import norm #for confidence intervals
from scipy.stats import chi2_contingency #For performing Chi square test.

## print(...) Question 3 and skip a line for easier reading. 
print("Question 3: How does home field advantage affect the probability of having a successful fourth down conversion?")
print()

# this program is intended to be run from the Question Work folder
## path is our variable for our relative path to the csv data file
# ../ goes up one folder
path = "../play_by_play_2025.csv"

## store csv data in pd DataFrame format
# pd.read_csv achieves this using our path
df = pd.read_csv(path)


#Keep only the 4th down attempts from the data
df = df.dropna(subset=["posteam"])         
df = df[(df["fourth_down_converted"] + df["fourth_down_failed"]) == 1]     #Include converted or failed attempts in set. 

#Label plays by either home or away
df["is_home"] = df["posteam"] == df["home_team"]

#Perform a Chi-Square test to determine if Home Field Advantage is significant.
#Create the 2x2 table of home team vs away team successful/failed conversions
table = pd.crosstab(df["is_home"], df["fourth_down_converted"])
print(table)
print()

#Print the overall conversion rates for each group
print("Home conversion rate:", df[df["is_home"] == True]["fourth_down_converted"].mean())
print("Away conversion rate:", df[df["is_home"] == False]["fourth_down_converted"].mean())
print()

#Perform Test!
chi2, p_value, dof, expected = chi2_contingency(table)

print("Chi-Square Statistic:", chi2)
print("p-value:", p_value)
print("Degrees of Freedom:", dof)
print()

#Determine if result is significant (using a 0.05 significance level)
if p_value < 0.05:
    print("Result: Statistically Significant. Home Field Advantage impacts the conversion rate!")
else:
    print("Result: Not Statistically Significant. Cannot say that Home Field Advantage impacts the conversion rate.")

#Group yards to go by 1-10, and make a bin for 11+ (due to low number of datapoints)
df["ydstogo_group"] = df["ydstogo"].clip(upper=11)

#print a table that tells us how many plays fall under each yard amount
#added this to check why the intervals were so large past 6 yards, its because attempts are very limited. 
print(pd.crosstab(df["ydstogo_group"], df["is_home"]))

#Set z at 1.96 (The multiplier for a 95% confidience)
z = norm.ppf(0.975)
# make the yards measure each yard till ten, and 11 to be used for 11+ attempts. 
yards = range(1,12)

#Define function to get the rates and errors as arrays.
def rate_and_ci(data):  
    rates = []     #Empty list to store rates
    errors = []    #Make another empty list for errors.
   
    for y in yards:
        plays = data[data["ydstogo_group"] == y] #Takeout the plays that happen at the specific yardage
        n = len(plays)   #n is the number of plays
        p = plays["fourth_down_converted"].mean()   # p is the conversion rate
        se = np.sqrt(p * (1 - p) / n) #Calculate the Standard Error
        rates.append(p) #add p to our rates list
        errors.append(z * se) #multiply standard error and the z for 95% C.I., add to list. 
   #Return two arrays, the rates and the error.
    return np.array(rates), np.array(errors) 

# calculate for both the home team and away team.
home_rate, home_err = rate_and_ci(df[df["is_home"] == True])
away_rate, away_err = rate_and_ci(df[df["is_home"] == False])

labels = [str(y) for y in range(1,11)] + ["11+"]

#Time to create the plot!
plt.errorbar(yards, home_rate, yerr=home_err, marker= "o", capsize = 4, label = "Home")
plt.errorbar(yards, away_rate, yerr=away_err, marker= "o", capsize=4, label="Away")
plt.xticks(yards, labels)
plt.xlabel("Yards To Go")
plt.ylabel("4th Down Conversion Rate")
plt.title("4th Down Conversion Rate: Home vs Away (95% Confidence)")
plt.ylim(0,1)
plt.legend()
plt.grid(alpha = 0.3)
plt.show()

