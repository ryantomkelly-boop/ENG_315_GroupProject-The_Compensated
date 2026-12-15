# ENG 315 Group Project-The Compensated (sub-task-1)

## Objective and Motivation(sub-task-2): 
We are analyzing the veteran’s association's (VA) total distribution of compensated funds throughout the fiscal year of 2025, excluding the 149,077 recipients who were taken off the program during that year. The motivation behind this program is to understand how VA benefits are spread throughout our country. This dataset gives us an insight into what countries receive the greatest number of benefits, what kind of recipients there are, including biological data such as age or gender, and how much certain recipients are receiving. The three questions we are asking are which state has the relationship between state recipient # and state county number with highest state total recipients and their respective largest counties, what is the ratio of male to female veteran disability compensation, and what is the distribution of compensation over age groups of 17-44, 45-64, and 65 + year old recipients?

## Implementation Details (sub-task-3 and sub-task-4):

### Sophia: Male-to-Female Ratio of Disability Compensation Recipients

**Question:** What is the ratio of male to female veterans receiving disability compensation?

**Method:** Use the FY 2025 Disability Compensation Recipients by County dataset to calculate male and female recipient totals, their percentages, and the male-to-female ratio. Check for missing or suppressed counts without treating blanks as zeros, and avoid counting summary totals twice.

**Statistical Test:** Use a chi-square goodness-of-fit test to determine whether the observed male and female recipient counts differ from an expected distribution. Select and justify the expected proportions before testing.

- **Null hypothesis:** The recipient proportions match the selected expected male/female proportions.
- **Alternative hypothesis:** The recipient proportions differ from the selected expected proportions.
- **Significance level:** 0.05. A p-value below 0.05 indicates a statistically significant difference.

**Metrics:** Male and female totals, percentages, male-to-female ratio, chi-square statistic, and p-value.

**Tools:** Python with pandas for organizing and calculating the data, SciPy’s `chisquare()` function for the test, and matplotlib for visualization.

**Plot:** A grouped bar graph comparing observed and expected male and female recipient counts.

### Ryan: Relationship between counties and total recipient numbers as well as the top 10 states with total recipient numbers and their county with the highest % of recipients

**Question:** how stage recipient count and total recipient count play a factor in distribution of VA benefits as well as the top 10 state with % of largest county to total state recipients

**Method:** The task required to complete the question is to make a code that can process the columns containing the number of recipients within each country and then summarize the total numbers between countries within a designated state. This process requires using pandas, which will allow the exported csv file’s column values to be read. Within this csv file, there are U.S territories which should not be accounted for, this is included in a different column comparatively to state/counties but should not be inputted in. For the correctly interpreted value, there is a column in the csv file labeled, “Total: Disability Compensation Recipients”, this shows the total value of recipients within a county. This must be expanded and summed together in groups of respected states. We must also additionally acquire counties There is a group row containing each state, their counties, and total population. These values can than be used for the derived values we want to create a relationship county number and recipient number for states. On top of that we can change the code to properly show graphs of our desired outcomes

**Test:** Creating a relationship value between total number of recipients vs county and to find the state with the highest total recipient and their respective county with the largest percent of recipients

- **Pandas:** Allows for code to read data points derived from columns/ rows and linear regression
  
- **Column selection:**
- Selecting Total: Disability Compensation Recipients to derive total number of disability recipients in each county
- Selecting Counties: to compare against total recipeints and each other in total recipient %
- Selecting states: so we can form all of our counties into correct groups
  
- **State restriction:** group states together to remove U.S territories from total set
  
- **Total Sum for each state:** sums total number of recipients in each state

- **Linear regression and relationship:**
 - create a linear relationship with counties and total recipients
 - create a linregress statement in order to create a best of fit curve 
 - create a logfit to reduce the aomunt of difference between the large values for a more fitted curve/ graph

  
- **Sort:** Sorting will create a list from the states in values of their total sum showing the highest valued state in terms of # of disability recipients

- **Graphing:**
- Total recipients vs Counties: will check total recipients in each state and the number of recipients in the county in a scatter graph with linear relationship line
- Raw vs squared values: will show the total recipients vs counties and their raw version and the one that ran through the log 10 to find the r^2 value versions of the graph

**Printing:**
- Printing will show the results of computation 
  
### Eduardo: Age Distribution of Disability Compensation Recipients

**Question:** How are US disability compensation recipients distributed across age groups?

**Method:** Utilizing the Disability Compensation Recipients database we assigned ourselves and using the NumPy and pandas libraries within python, calculate the total recipients of each age group (17-44, 45-64 and 65+), contrast them with the overall total recipients and calculate percentages for each of the age groups compared to the total.

**Statistical Test:** Use a chi-square goodness-of-fit test to determine if the results of the calculation fit our expected output. Said previous output can be determined manually with a variable and justified.

- **Null hypothesis:** The recipient proportions match the selected expected age variety proportions.
- **Alternative hypothesis:** The recipient proportions are skewed from the expected results.
- **Significance level:** 0.05. A p-value below 0.05 indicates a statistically significant difference.      

**Metrics:** Overall total recipients, the total per each age group, the percentage of each agegroup compared to the total, chi-square statistic, and p-value.

**Tools:** Python with pandas for organizing and calculating the data, SciPy’s `chisquare()` function for the test, and matplotlib for visualization.

**Plot:** A Pie graph comparing the percentages of each age group



## Results (sub-task-6)

**Question #1:**
Top 10 States with most recipients: Texas 682628.0, Florida 538014.0, California  502173.0
North Carolina 286763.0, Virginia 275063.0, Georgia 273766, Ohio 191332, Washington 173242, Pennsylvania 171698, Tennessee 168911 
The state with the most US disability compensation recipients is: Texas

<img width="1191" height="613" alt="image" src="https://github.com/user-attachments/assets/c59a8071-0f43-4ef5-b49c-605468ac42dc" />



Correlation between total recipients and counties: Raw values r= 0.3698, p=2.80733-6, r^2 values r2 = 0.3558, p = 4.849e-6, slope=.59

<img width="1297" height="591" alt="image" src="https://github.com/user-attachments/assets/af8586e3-30dd-443a-8cdd-845bb68e813a" />


**Question #2:**
FY 2025 VA disability compensation recipients
Scope: counties and county equivalents in the 50 states and D.C.
County rows with both counts reported: 2,680 of 3,144
County rows excluded for missing counts: 464
Male: 5,416,686 (87.19%)
Female: 795,740 (12.81%)
Total with a reported male or female count in included rows: 6,212,426
Male-to-female ratio: 6.81:1
Expected under an equal split: 3,106,213.0 in each group
Chi-square (df = 1): 3,437,166.40
p-value: p < 0.001

<img width="1440" height="900" alt="recipient_ratio" src="https://github.com/user-attachments/assets/aeeb5b3a-8eb5-46ee-9c70-a9a8ee8105e0" />



**Question #3:**
Overall reported recipients: 6,331,627
Age 17-44: 1,823,031 (28.79%)
Age 45-64: 2,112,779 (33.37%)
Age 65+: 2,392,605 (37.79%)
Total reported age counts: 6,328,415
Unaccounted difference: 3,212 (statistically unimportant, .05%)

<img width="1050" height="900" alt="recipient_ratio" src="https://github.com/ryantomkelly-boop/ENG_315_GroupProject-The_Compensated/blob/ee5c26136134cb1498442aa6ec52e1f2b149d5ad/Task%203%20Coding/task%203.png" />


## Conclusions(sub-task-7):

**Question #1:** We were able to find 1st that our predicted highest recipient of Texas was the same determined result. We received the same hypothesized value 682,628 recipients within said state. With the plotted log graph, we are able to see a linear regressed relationship between the two variable of counties in state and total recipients in respective state. Though there is a defined relationship, this doesn't paint the whole picture that we could see with more data. Population data plays a key role in how many recipients are within each county. This missing data is likely a deeper connection to the relationship found between the two variables.


**Question #2:** 
The results showed a clear difference between the number of male and female veterans receiving disability compensation. Approximately 87.19% of recipients were male, while 12.81% were female, resulting in a male-to-female ratio of 6.81:1.

The chi-square goodness-of-fit test produced a p-value of less than 0.001. Since this is below the significance level of 0.05, we rejected the null hypothesis and concluded that the distribution was significantly different from an equal 50/50 distribution.

Although there were significantly more male recipients than female recipients, this does not necessarily mean that male veterans are more likely to receive disability compensation. Additional information about the overall male and female veteran populations would be needed to determine this. Future analysis could also include military service history, age, and disability ratings to better understand the difference.

**Question #3:** The hypothesis presented that all the groups would be roughly divided into thirds by the group who compiled the data was proven wrong with a 28.8/33.4/37.8 split of the results instead. This is also shown in the graph alongside their overall group counts.
This is indicative, in retrospect, of the fact that younger people who obtain a disability grow up to be older people who still have said disability. This means that even if the disabilities impacted people of each age group equally, the older demographics include people who obtained the disability(ies) before having entered that age group, hence skewing the data in their favor.

**Actions that need to be completed:**

**Ryan:** Actions that require to be allow for further understanding of relationship between number of recipients in state and number of counties in said requires population data. Population data including county and state numbers would allow for a deeper understanding as to how counties and recipients truly relate to each other. By being able to see both the total population of states and their counties to their respective recipient values, we could further determine true concentration of VA users. The lack of this data does not falsify current findings, rather leaves open for more questions on how these points of data truly relate in other ways.

