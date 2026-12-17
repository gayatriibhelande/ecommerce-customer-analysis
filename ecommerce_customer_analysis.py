#!/usr/bin/env python
# coding: utf-8

# # E-Commerce Customer Purchase Behaviour Analysis Using Python
# **Internship:** ML Research Specialist, YuvaIntern  
# **Assessment:** Data Science Fundamentals  
# **Author:** [Your Full Name]
# 
# This notebook covers all six assessment objectives and the main project. Run the cells from top to bottom (**Runtime → Run all**).

# ## Objective 1: Data Science Fundamentals
# **Data Science** is the practice of collecting, cleaning, analysing and interpreting data to support better decisions. It combines programming, statistics and domain knowledge.
# 
# **Lifecycle:** Problem definition → Data collection → Data cleaning → Exploration → Analysis → Interpretation → Communication
# 
# | Type of analysis | Question | E-commerce example |
# |---|---|---|
# | Descriptive | What happened? | Average spend last month |
# | Diagnostic | Why did it happen? | Sales fell because completion rates fell |
# | Predictive | What will happen? | Which customers will buy next month |
# | Prescriptive | What should we do? | Send discounts to low-completion customers |
# 
# **Applications:** e-commerce recommendations, healthcare risk prediction, banking fraud detection, education tracking, transport planning, entertainment suggestions.

# ### Program 1.1: Data science lifecycle as a Python list
# **Aim:** Show the lifecycle using a list and a loop.

# In[1]:


lifecycle = [
    "Problem definition", "Data collection", "Data cleaning",
    "Exploration", "Analysis", "Interpretation", "Communication",
]
for number, stage in enumerate(lifecycle, start=1):
    print(number, "-", stage)


# ## Objective 2: Python Programming Basics

# ### Program 2.1: Variables and data types
# **Aim:** Store e-commerce information in variables and check their types.

# In[2]:


customer_name = "Aarav Sharma"
customer_age = 28
total_spend = 4599.50
is_premium_member = True

print("Name:", customer_name, "| Type:", type(customer_name))
print("Age:", customer_age, "| Type:", type(customer_age))
print("Spend:", total_spend, "| Type:", type(total_spend))
print("Premium:", is_premium_member, "| Type:", type(is_premium_member))


# ### Program 2.2: Operators
# **Aim:** Use arithmetic, comparison and logical operators.

# In[3]:


electronics = 3000
fashion = 1500
grocery = 800

total = electronics + fashion + grocery
average = total / 3
print("Total spend:", total)
print("Average spend:", round(average, 2))
print("Whole-number division:", total // 3)
print("Remainder:", total % 3)
print("Fashion squared:", 5 ** 2)

print("Electronics > Fashion?", electronics > fashion)
print("Grocery == 800?", grocery == 800)

print("Total > 5000 and Grocery < 1000?", total > 5000 and grocery < 1000)
print("Fashion > 2000 or Grocery > 700?", fashion > 2000 or grocery > 700)


# ### Program 2.3: Conditional statements
# **Aim:** Make decisions with `if`, `elif`, `else`.

# In[4]:


total_spend = 7500

if total_spend >= 10000:
    category = "High Value"
elif total_spend >= 5000:
    category = "Medium Value"
else:
    category = "Low Value"

print("Total spend:", total_spend)
print("Customer category:", category)


# ### Program 2.4: Loops
# **Aim:** Repeat actions with `for` and `while`.

# In[5]:


spends = [1200, 4500, 8000, 15000]

for spend in spends:
    if spend >= 10000:
        print(spend, "-> High Value")
    elif spend >= 5000:
        print(spend, "-> Medium Value")
    else:
        print(spend, "-> Low Value")

orders = 1
while orders <= 3:
    print("Processing order number", orders)
    orders = orders + 1


# ### Program 2.5: Functions
# **Aim:** Write reusable blocks of code.

# In[6]:


def calculate_total(electronics, fashion, grocery):
    """Return the total spend across three categories."""
    return electronics + fashion + grocery

def get_customer_category(total_spend):
    """Return a customer category based on total spend."""
    if total_spend >= 10000:
        return "High Value"
    elif total_spend >= 5000:
        return "Medium Value"
    else:
        return "Low Value"

total = calculate_total(3000, 1500, 800)
print("Total:", total)
print("Category:", get_customer_category(total))

total2 = calculate_total(9000, 4000, 2500)
print("Total:", total2)
print("Category:", get_customer_category(total2))


# ### Program 2.6: Lists
# **Aim:** Store and change an ordered collection.

# In[7]:


categories = ["Electronics", "Fashion", "Grocery"]

print("All categories:", categories)
print("First item:", categories[0])
print("Last item:", categories[-1])

categories.append("Books")
print("After adding Books:", categories)

categories.remove("Grocery")
print("After removing Grocery:", categories)

print("Number of items:", len(categories))


# ### Program 2.7: Tuples
# **Aim:** Store values that should not change.

# In[8]:


shop_location = (18.5204, 73.8567)

print("Latitude:", shop_location[0])
print("Longitude:", shop_location[1])
print("Type:", type(shop_location))

try:
    shop_location[0] = 20.0
except TypeError:
    print("Error: a tuple cannot be changed.")


# ### Program 2.8: Dictionaries
# **Aim:** Store data as key-value pairs.

# In[9]:


customer = {
    "id": "C001",
    "name": "Aarav Sharma",
    "age": 28,
    "total_spend": 5300,
}

print("Name:", customer["name"])
print("Spend:", customer["total_spend"])

customer["city"] = "Pune"
customer["total_spend"] = 6000
print("Updated dictionary:", customer)

for key, value in customer.items():
    print(key, "=", value)


# ### Program 2.9: Sets
# **Aim:** Store unique values and remove duplicates.

# In[10]:


purchases = ["Fashion", "Electronics", "Fashion", "Grocery", "Electronics"]

unique_purchases = set(purchases)
print("Original list:", purchases)
print("Number of unique categories:", len(unique_purchases))

set_a = {"Electronics", "Fashion", "Grocery"}
set_b = {"Fashion", "Books"}
print("Common items:", set_a & set_b)
print("Combined (sorted):", sorted(set_a | set_b))


# ### Program 2.10: Basic file handling
# **Aim:** Write text to a file and read it back.

# In[11]:


with open("customers.txt", "w") as file:
    file.write("C001,Aarav Sharma,5300\n")
    file.write("C002,Diya Patel,15500\n")

with open("customers.txt", "a") as file:
    file.write("C003,Rohan Mehta,2200\n")

with open("customers.txt", "r") as file:
    content = file.read()

print("File content:")
print(content)

with open("customers.txt", "r") as file:
    lines = file.readlines()
print("Number of lines:", len(lines))


# ## Objective 3: Statistical Foundations
# | Measure | Formula |
# |---|---|
# | Mean | sum of values ÷ number of values |
# | Median | middle value of sorted data |
# | Mode | most frequent value |
# | Sample variance | Σ(x − mean)² ÷ (n − 1) |
# | Standard deviation | √variance |
# | Percentile | value below which a given % of data falls |
# | Probability | favourable outcomes ÷ total outcomes |
# | Pearson correlation (r) | Σ(x − x̄)(y − ȳ) ÷ √[Σ(x − x̄)² · Σ(y − ȳ)²] |

# ### Program 3.1: Mean, median and mode
# **Aim:** Use Python's `statistics` library.

# In[12]:


import statistics

spend = [2000, 3000, 3000, 4000, 5000, 6000, 7000, 8000, 22000]

print("Data:", spend)
print("Mean:", round(statistics.mean(spend), 2))
print("Median:", statistics.median(spend))
print("Mode:", statistics.mode(spend))

manual_mean = sum(spend) / len(spend)
print("Manual mean:", round(manual_mean, 2))


# ### Program 3.2: Mean, median and mode with NumPy
# **Aim:** Repeat the calculation with NumPy.

# In[13]:


import numpy as np
import statistics

spend = np.array([2000, 3000, 3000, 4000, 5000, 6000, 7000, 8000, 22000])

print("Mean:", round(np.mean(spend), 2))
print("Median:", np.median(spend))
print("Mode:", statistics.mode(spend.tolist()))
print("Minimum:", np.min(spend))
print("Maximum:", np.max(spend))


# ### Program 3.3: Variance and standard deviation
# **Aim:** Measure the spread of spending. (Corrected version: the sample variance is checked by hand.)

# In[14]:


import statistics

spend = [2000, 3000, 3000, 4000, 5000, 6000, 7000, 8000, 22000]
mean_value = statistics.mean(spend)

print("Mean:", round(mean_value, 2))
print("Sample variance:", round(statistics.variance(spend), 2))
print("Sample standard deviation:", round(statistics.stdev(spend), 2))
print("Population variance:", round(statistics.pvariance(spend), 2))
print("Population standard deviation:", round(statistics.pstdev(spend), 2))

squared_differences = [(x - mean_value) ** 2 for x in spend]
manual_variance = sum(squared_differences) / (len(spend) - 1)
print("Manual sample variance:", round(manual_variance, 2))


# ### Program 3.4: Percentiles and quartiles
# **Aim:** Find the values that split the data into parts.

# In[15]:


import numpy as np

spend = np.array([2000, 3000, 3000, 4000, 5000, 6000, 7000, 8000, 22000])

q1 = np.percentile(spend, 25)
q2 = np.percentile(spend, 50)
q3 = np.percentile(spend, 75)
p90 = np.percentile(spend, 90)

print("25th percentile (Q1):", q1)
print("50th percentile (Median):", q2)
print("75th percentile (Q3):", q3)
print("90th percentile:", round(p90, 1))
print("IQR (Q3 - Q1):", q3 - q1)


# ### Program 3.5: Basic probability
# **Aim:** Calculate simple, complementary, joint and conditional probability, and check one by simulation.
# 
# **Explanation:** Probability = favourable outcomes ÷ total outcomes, always between 0 and 1.

# In[16]:


import numpy as np

# 1. Simple probability: 60 of 100 visitors bought something
p_buy = 60 / 100
print("P(buy):", p_buy)

# 2. Complement: probability of NOT buying
print("P(not buy):", round(1 - p_buy, 2))

# 3. Two independent events: buy AND be a premium member
p_premium = 0.20
print("P(buy and premium) if independent:", round(p_buy * p_premium, 2))

# 4. Conditional probability from a table of 100 customers
premium_bought = 15
premium_not_bought = 5
premium_total = premium_bought + premium_not_bought
print("P(buy | premium):", premium_bought / premium_total)

# 5. Simulation: 10,000 visitors, each buys with probability 0.6
rng = np.random.default_rng(42)
visitors = rng.random(10000) < 0.6
print("Simulated share who bought:", visitors.mean())


# ### Program 3.6: Correlation
# **Aim:** Measure how strongly two variables move together using Pearson's r.
# 
# **Explanation:** r ranges from −1 to +1. Near +1 means both rise together, near −1 means one rises as the other falls, near 0 means no linear relationship.

# In[17]:


import numpy as np
import pandas as pd

browsing_hours = [2, 4, 6, 8, 10]
spend = [3000, 5000, 6500, 8000, 10500]

# Manual calculation using the formula
x = np.array(browsing_hours)
y = np.array(spend)
x_diff = x - x.mean()
y_diff = y - y.mean()
r_manual = (x_diff * y_diff).sum() / np.sqrt((x_diff ** 2).sum() * (y_diff ** 2).sum())
print("Manual r:", round(r_manual, 4))

# Using NumPy and Pandas
print("NumPy r:", round(np.corrcoef(x, y)[0, 1], 4))
data = pd.DataFrame({"browsing_hours": x, "spend": y})
print("Pandas r:", round(data["browsing_hours"].corr(data["spend"]), 4))


# ## Objective 4: Data Types and Structures
# | Type | Meaning | Example | Typical handling |
# |---|---|---|---|
# | Numerical | Measurable numbers | Age, spend | Mean, median, std, correlation, histograms |
# | Categorical (nominal) | Labels without order | Gender, payment method | Counts, mode, bar charts, group-by |
# | Ordinal | Labels with a meaningful order | Rating: Poor < Average < Good | Ordered categories, median, ordered bar charts |
# | Datetime | Dates and times | Order date | Convert with `to_datetime`, extract month/weekday, differences |
# | Text | Free text | Product review | Clean (lower, strip), split into words, count, search |

# ### Program 4.1: Handling all five data types with Pandas
# **Aim:** Create a small table with all five types and handle each correctly.

# In[18]:


import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105],
    "amount": [1200.50, 890.00, 4500.75, 150.25, 2300.00],            # numerical
    "payment_method": ["UPI", "Card", "UPI", "Cash", "Card"],          # categorical
    "rating": ["Good", "Poor", "Excellent", "Average", "Good"],        # ordinal
    "order_date": ["2026-01-05", "2026-01-18", "2026-02-02", "2026-02-14", "2026-03-01"],  # datetime
    "review": ["  Fast delivery, great quality ", "Late and damaged",
               "Excellent product!", "Okay for the price", "Good value, will buy again"],  # text
})

# Numerical
print("Mean amount:", round(orders["amount"].mean(), 2))
print("Max amount:", orders["amount"].max())

# Categorical
print()
print(orders["payment_method"].value_counts())

# Ordinal: give the categories an order
rating_order = ["Poor", "Average", "Good", "Excellent"]
orders["rating"] = pd.Categorical(orders["rating"], categories=rating_order, ordered=True)
print()
print("Best rating:", orders["rating"].max())
print("Ratings of Good or better:", (orders["rating"] >= "Good").sum())

# Datetime
orders["order_date"] = pd.to_datetime(orders["order_date"])
orders["order_month"] = orders["order_date"].dt.month_name()
print()
print("Days between first and last order:", (orders["order_date"].max() - orders["order_date"].min()).days)
print(orders[["order_date", "order_month"]])

# Text
orders["review_clean"] = orders["review"].str.strip().str.lower()
orders["word_count"] = orders["review_clean"].str.split().str.len()
orders["mentions_delivery"] = orders["review_clean"].str.contains("delivery")
print()
print(orders[["review_clean", "word_count", "mentions_delivery"]])

print()
print(orders.dtypes)


# ## Objective 5: Data Science Best Practices
# 1. **Clean coding:** short, readable lines and small functions.
# 2. **Meaningful names:** `total_spend` instead of `ts` or `x`.
# 3. **Proper data handling:** keep the raw data untouched, clean a copy, check missing values and duplicates.
# 4. **Documentation:** comments, docstrings and a README.
# 5. **Reproducible analysis:** fixed random seed, code that runs top to bottom, saved data files.
# 6. **Responsible interpretation:** correlation is not causation, outliers matter, and sample data may not represent everyone.

# ### Program 5.1: Clean coding, naming and documentation
# **Aim:** Compare unclear code with clean, documented code.

# In[19]:


# Unclear version
def f(a, b, c):
    return (a + b + c) / 3

# Clean version
def calculate_average_spend(electronics, fashion, grocery):
    """Return the average of three category spends.

    Parameters:
        electronics, fashion, grocery: spend amounts in rupees.
    Returns:
        The average spend as a float.
    """
    total_spend = electronics + fashion + grocery
    return total_spend / 3

print("Unclear version:", f(3000, 1500, 800))
print("Clean version:", round(calculate_average_spend(3000, 1500, 800), 2))
help(calculate_average_spend)


# ### Program 5.2: Reproducibility and proper data handling
# **Aim:** Show why a random seed matters and why the raw data must be kept safe.

# In[20]:


import numpy as np
import pandas as pd

# Same seed gives the same numbers every time
first_run = np.random.default_rng(42).integers(1, 100, 5)
second_run = np.random.default_rng(42).integers(1, 100, 5)
different_seed = np.random.default_rng(7).integers(1, 100, 5)
print("Seed 42, run 1:", first_run)
print("Seed 42, run 2:", second_run)
print("Seed 7:        ", different_seed)
print("Runs identical?", (first_run == second_run).all())

# Keep the raw data, clean a copy
raw = pd.DataFrame({"age": [25, None, 31], "spend": [1000, 2000, 1500]})
clean = raw.copy()
clean["age"] = clean["age"].fillna(clean["age"].median())
print()
print("Raw data (unchanged):")
print(raw)
print("Cleaned copy:")
print(clean)


# ### Program 5.3: Responsible interpretation
# **Aim:** Show that outliers and correlation need careful interpretation.

# In[21]:


import numpy as np

ice_cream_sales = [10, 20, 30, 40, 50]
sunburn_cases = [2, 4, 6, 8, 10]
r = np.corrcoef(ice_cream_sales, sunburn_cases)[0, 1]
print("Correlation between ice cream sales and sunburn cases:", round(r, 2))
print("High correlation, but ice cream does NOT cause sunburn.")
print("Hot weather is a hidden factor that affects both.")

with_outlier = [2000, 3000, 4000, 5000, 60000]
print()
print("Mean with outlier:", np.mean(with_outlier))
print("Median with outlier:", np.median(with_outlier))
print("The median describes a typical customer better here.")


# # MAIN PROJECT: E-Commerce Customer Purchase Behaviour Analysis
# **Goal:** Understand how browsing time, purchase completion and category spending relate to customer value.
# 
# **Important:** the dataset is **synthetic** (generated by code with a fixed random seed). It is made for learning and does not describe real customers.

# ### Step 1: Import libraries and create the dataset
# **Aim:** Create 100 customer records and save them as a CSV file. A few missing values and one duplicate row are added on purpose so we can practise cleaning.

# In[22]:


import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statistics

os.makedirs("data", exist_ok=True)
os.makedirs("charts", exist_ok=True)

rng = np.random.default_rng(42)
number_of_customers = 100

male_names = ["Aarav", "Rohan", "Arjun", "Vihaan", "Kabir", "Aditya", "Rahul", "Karan", "Nikhil", "Siddharth"]
female_names = ["Diya", "Ananya", "Priya", "Isha", "Meera", "Sneha", "Kavya", "Neha", "Riya", "Pooja"]
last_names = ["Sharma", "Patel", "Mehta", "Iyer", "Reddy", "Khan", "Singh", "Gupta", "Joshi", "Nair", "Kulkarni", "Desai"]

gender = rng.choice(["Male", "Female"], number_of_customers)
customer_name = [rng.choice(male_names if g == "Male" else female_names) + " " + rng.choice(last_names) for g in gender]
age = rng.integers(18, 60, number_of_customers)
browsing_hours = rng.uniform(1, 15, number_of_customers).round(1)
completion_rate = np.clip(30 + 2.5 * browsing_hours + rng.normal(0, 12, number_of_customers), 10, 100).round(1)
electronics = np.clip(1000 + 700 * browsing_hours + 60 * completion_rate + rng.normal(0, 3000, number_of_customers), 500, None).round(0)
fashion = np.clip(500 + 300 * browsing_hours + 30 * completion_rate + rng.normal(0, 1500, number_of_customers), 200, None).round(0)
grocery = np.clip(800 + 100 * browsing_hours + 10 * completion_rate + rng.normal(0, 600, number_of_customers), 200, None).round(0)

raw_data = pd.DataFrame({
    "Customer ID": ["C" + str(i).zfill(3) for i in range(1, number_of_customers + 1)],
    "Customer Name": customer_name,
    "Age": age.astype(float),
    "Gender": gender,
    "Browsing Hours": browsing_hours,
    "Purchase Completion Rate": completion_rate,
    "Electronics Spend": electronics,
    "Fashion Spend": fashion,
    "Grocery Spend": grocery,
})

# Add deliberate problems for the cleaning step
raw_data.loc[[4, 17, 33, 58], "Age"] = np.nan
raw_data.loc[[9, 41, 72], "Browsing Hours"] = np.nan
raw_data.loc[[12, 66, 85], "Fashion Spend"] = np.nan
raw_data.loc[[25, 90], "Gender"] = np.nan
raw_data = pd.concat([raw_data, raw_data.iloc[[10]]], ignore_index=True)   # one duplicate row

raw_data.to_csv("data/ecommerce_customers_raw.csv", index=False)
print("Raw dataset created and saved. Rows and columns:", raw_data.shape)


# ### Step 2: Load the dataset and inspect it
# **Aim:** Look at the first rows, size, column types and basic summary.

# In[23]:


df = pd.read_csv("data/ecommerce_customers_raw.csv")

print("First 5 rows:")
print(df.head())
print()
print("Shape (rows, columns):", df.shape)
print()
df.info()
print()
print(df.describe().round(2))


# ### Step 3: Data cleaning and handling missing values
# **Aim:** Find missing values and duplicates, then fix them.
# 
# **Method:** numeric gaps are filled with the **median** (not affected by outliers), the text gap (Gender) with the **mode**, and the duplicate row is removed.

# In[24]:


print("Missing values before cleaning:")
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().copy()

for column in ["Age", "Browsing Hours", "Fashion Spend"]:
    df[column] = df[column].fillna(df[column].median())
df["Gender"] = df["Gender"].fillna(df["Gender"].mode()[0])
df["Age"] = df["Age"].astype(int)

print()
print("Missing values after cleaning:")
print(df.isnull().sum())
print("Rows after removing duplicate:", len(df))


# ### Step 4: Data type identification
# **Aim:** Check the type of every column and classify it as numerical, categorical, etc.

# In[25]:


print(df.dtypes)

column_types = {
    "Customer ID": "Categorical (identifier)",
    "Customer Name": "Text",
    "Age": "Numerical (discrete)",
    "Gender": "Categorical (nominal)",
    "Browsing Hours": "Numerical (continuous)",
    "Purchase Completion Rate": "Numerical (continuous, percentage)",
    "Electronics Spend": "Numerical (continuous)",
    "Fashion Spend": "Numerical (continuous)",
    "Grocery Spend": "Numerical (continuous)",
}
print()
for column, kind in column_types.items():
    print(column, "->", kind)


# ### Step 5: Data manipulation
# **Aim:** Create Total Spend, Average Spend and Customer Category, then sort, filter and group.
# 
# **Category rule:** Low Value below ₹12,000, Medium Value ₹12,000 to below ₹18,000, High Value ₹18,000 and above.

# In[26]:


def get_customer_category(total_spend):
    """Return Low, Medium or High Value based on total spend in rupees."""
    if total_spend >= 18000:
        return "High Value"
    elif total_spend >= 12000:
        return "Medium Value"
    else:
        return "Low Value"

spend_columns = ["Electronics Spend", "Fashion Spend", "Grocery Spend"]
df["Total Spend"] = df[spend_columns].sum(axis=1)
df["Average Spend"] = (df["Total Spend"] / 3).round(2)
df["Customer Category"] = df["Total Spend"].apply(get_customer_category)

df.to_csv("data/ecommerce_customers_clean.csv", index=False)

print(df.head())
print()
print("Top 5 customers by total spend:")
print(df.sort_values("Total Spend", ascending=False)[["Customer ID", "Customer Name", "Total Spend"]].head(5).to_string(index=False))
print()
print("Customers with completion rate above 80%:", len(df[df["Purchase Completion Rate"] > 80]))
print()
print("Customer category counts:")
print(df["Customer Category"].value_counts())
print()
print("Average total spend by gender:")
print(df.groupby("Gender")["Total Spend"].mean().round(2))


# ### Step 6: Statistical calculations
# **Aim:** Calculate mean, median, mode, variance, standard deviation and percentiles for Total Spend.

# In[27]:


total = df["Total Spend"]

print("Mean:", round(total.mean(), 2))
print("Median:", total.median())
print("Mode:", statistics.mode(total.round(-3)), "(Total Spend rounded to the nearest 1000)")
print("Sample variance:", round(total.var(), 2))
print("Sample standard deviation:", round(total.std(), 2))
print("Minimum:", total.min())
print("Maximum:", total.max())
print("25th percentile:", total.quantile(0.25))
print("75th percentile:", total.quantile(0.75))
print("90th percentile:", round(total.quantile(0.90), 1))
print()
print("Summary of the main numeric columns:")
print(df[["Age", "Browsing Hours", "Purchase Completion Rate", "Total Spend"]].describe().round(2))


# **Interpretation:** The average total spend is about ₹15,453 and the median is ₹15,042, so the two are close and the data is fairly balanced (no extreme outliers). The standard deviation of about ₹6,208 shows a wide spread between customers. The middle 50% of customers spend between ₹10,631 and ₹20,417.

# ### Step 7: Category-wise spending analysis
# **Aim:** Compare Electronics, Fashion and Grocery spending (this replaces the 'subject-wise analysis').

# In[28]:


category_summary = df[spend_columns].agg(["mean", "median", "std", "min", "max"]).round(2)
print(category_summary)

category_totals = df[spend_columns].sum()
category_share = (category_totals / category_totals.sum() * 100).round(1)
print()
print("Total spend per category (Rs):")
print(category_totals)
print()
print("Share of total spend (%):")
print(category_share)

plt.figure(figsize=(7, 4.5))
plt.bar(["Electronics", "Fashion", "Grocery"], df[spend_columns].mean(), color=["#4C72B0", "#DD8452", "#55A868"])
plt.title("Average Spend per Customer by Category")
plt.ylabel("Average spend (Rs)")
plt.tight_layout()
plt.savefig("charts/chart1_category_spend.png", dpi=150)
plt.show()


# **Interpretation:** Electronics is the highest-spending category (average ₹9,268, about 60% of all spending), followed by Fashion (₹4,153, 26.9%) and Grocery (₹2,032, 13.2%). Electronics also varies the most between customers (std ₹4,178).

# ### Step 8: Purchase completion rate and spending
# **Aim:** See whether higher completion rates go with higher spending.

# In[29]:


completion_bands = pd.cut(df["Purchase Completion Rate"], bins=[0, 40, 60, 80, 100],
                          labels=["Below 40%", "40-60%", "60-80%", "80-100%"])
print(df.groupby(completion_bands, observed=True)["Total Spend"].agg(["count", "mean"]).round(2))

plt.figure(figsize=(7, 4.5))
plt.scatter(df["Purchase Completion Rate"], df["Total Spend"], alpha=0.7, color="#4C72B0")
slope, intercept = np.polyfit(df["Purchase Completion Rate"], df["Total Spend"], 1)
x_line = np.linspace(df["Purchase Completion Rate"].min(), df["Purchase Completion Rate"].max(), 50)
plt.plot(x_line, slope * x_line + intercept, color="red", label="Trend line")
plt.title("Purchase Completion Rate vs Total Spend")
plt.xlabel("Purchase completion rate (%)")
plt.ylabel("Total spend (Rs)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/chart4_completion_vs_spend.png", dpi=150)
plt.show()


# **Interpretation:** Average total spend rises with every completion band, from about ₹9,837 (below 40%) to ₹23,307 (80-100%). Only 2 customers are in the top band, so that last figure is based on very little data. The trend line slopes upward.

# ### Step 9: Browsing hours and spending
# **Aim:** See whether more browsing time goes with higher spending.

# In[30]:


browsing_bands = pd.cut(df["Browsing Hours"], bins=[0, 5, 10, 15],
                        labels=["0-5 hours", "5-10 hours", "10-15 hours"])
print(df.groupby(browsing_bands, observed=True)["Total Spend"].agg(["count", "mean"]).round(2))

plt.figure(figsize=(7, 4.5))
plt.scatter(df["Browsing Hours"], df["Total Spend"], alpha=0.7, color="#55A868")
slope, intercept = np.polyfit(df["Browsing Hours"], df["Total Spend"], 1)
x_line = np.linspace(df["Browsing Hours"].min(), df["Browsing Hours"].max(), 50)
plt.plot(x_line, slope * x_line + intercept, color="red", label="Trend line")
plt.title("Browsing Hours vs Total Spend")
plt.xlabel("Browsing hours per week")
plt.ylabel("Total spend (Rs)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/chart5_browsing_vs_spend.png", dpi=150)
plt.show()


# **Interpretation:** Customers who browse 10-15 hours a week spend about ₹21,481 on average, which is more than double the ₹10,308 of customers who browse 0-5 hours. The scatter plot shows a clear upward pattern.

# ### Step 10: Correlation analysis
# **Aim:** Measure the relationships between all numeric columns and show them as a heatmap.

# In[31]:


numeric_columns = ["Age", "Browsing Hours", "Purchase Completion Rate",
                   "Electronics Spend", "Fashion Spend", "Grocery Spend", "Total Spend"]
correlation = df[numeric_columns].corr().round(2)
print(correlation)

fig, ax = plt.subplots(figsize=(8, 6))
image = ax.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(numeric_columns)))
ax.set_yticks(range(len(numeric_columns)))
ax.set_xticklabels(numeric_columns, rotation=45, ha="right")
ax.set_yticklabels(numeric_columns)
for i in range(len(numeric_columns)):
    for j in range(len(numeric_columns)):
        ax.text(j, i, correlation.iloc[i, j], ha="center", va="center", fontsize=8)
fig.colorbar(image)
ax.set_title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("charts/chart6_correlation_heatmap.png", dpi=150)
plt.show()


# **Interpretation:**
# - Browsing Hours and Total Spend: **r = 0.81** (strong positive).
# - Purchase Completion Rate and Total Spend: **r = 0.64** (moderate to strong positive).
# - Age and Total Spend: **r = -0.01** (no relationship).
# - Browsing Hours and Completion Rate are themselves correlated (**0.64**), so their effects on spending overlap and cannot be separated by correlation alone.
# - Correlation shows that variables move together. It does **not** prove that one causes the other.

# ### Step 11: More visualizations
# **Aim:** Show the distribution of total spend and the customer categories.

# In[32]:


plt.figure(figsize=(7, 4.5))
plt.hist(df["Total Spend"], bins=10, color="#8172B2", edgecolor="white")
plt.axvline(df["Total Spend"].mean(), color="red", linestyle="--", label="Mean")
plt.axvline(df["Total Spend"].median(), color="black", linestyle=":", label="Median")
plt.title("Distribution of Total Spend")
plt.xlabel("Total spend (Rs)")
plt.ylabel("Number of customers")
plt.legend()
plt.tight_layout()
plt.savefig("charts/chart2_total_spend_hist.png", dpi=150)
plt.show()

category_counts = df["Customer Category"].value_counts().reindex(["Low Value", "Medium Value", "High Value"])
plt.figure(figsize=(6, 6))
plt.pie(category_counts, labels=category_counts.index, autopct="%1.1f%%", colors=["#C44E52", "#DD8452", "#55A868"], startangle=90)
plt.title("Customer Category Distribution")
plt.tight_layout()
plt.savefig("charts/chart3_customer_category.png", dpi=150)
plt.show()


# **Interpretation:** The histogram shows total spend spread fairly evenly between about ₹3,000 and ₹31,000, with the mean and median almost on top of each other. The pie chart shows the categories are roughly balanced: 36% Low Value, 31% Medium Value and 33% High Value.

# ### Step 12: Final summary of observations
# **Aim:** Print the key numbers that support the conclusions.

# In[33]:


print("Total customers analysed:", len(df))
print("Average total spend: Rs", round(df["Total Spend"].mean(), 2))
print("Highest-spending category:", df[spend_columns].mean().idxmax())
print("Correlation (browsing hours, total spend):", round(df["Browsing Hours"].corr(df["Total Spend"]), 2))
print("Correlation (completion rate, total spend):", round(df["Purchase Completion Rate"].corr(df["Total Spend"]), 2))
print("Correlation (age, total spend):", round(df["Age"].corr(df["Total Spend"]), 2))
print("Customer categories:")
print(df["Customer Category"].value_counts().to_string())


# ### Observations and conclusions
# 1. The dataset has 100 customers after cleaning (1 duplicate removed, 12 missing values filled).
# 2. Average total spend is about ₹15,453, with a wide spread (standard deviation ≈ ₹6,208).
# 3. Electronics accounts for about 60% of spending, Fashion about 27% and Grocery about 13%.
# 4. More browsing time goes with higher spending (r = 0.81), and a higher completion rate also goes with higher spending (r = 0.64).
# 5. Age has almost no relationship with spending (r = -0.01).
# 6. **Limitations:** the data is synthetic, there are only 100 rows, and the relationships here are built into the data generator. Real customer data should be analysed before any business decision, and correlation does not prove cause.

# # Objective 6: Fundamentals Assignments
# Five practical assignments covering Python, statistics, data types, data manipulation and basic data analysis.

# ### Assignment 1: Python programming
# **Aim:** Use a function, a loop, a dictionary and a condition to process order values.

# In[34]:


def summarise_orders(order_values):
    """Return a dictionary summarising a list of order values."""
    large_orders = 0
    for value in order_values:
        if value > 1000:
            large_orders = large_orders + 1
    return {
        "count": len(order_values),
        "total": sum(order_values),
        "average": round(sum(order_values) / len(order_values), 2),
        "large_orders": large_orders,
    }

order_values = [450, 1200, 800, 2500, 300, 1800]
summary = summarise_orders(order_values)
for key, value in summary.items():
    print(key, "=", value)


# ### Assignment 2: Statistics
# **Aim:** Calculate descriptive statistics for product prices and detect outliers with the IQR rule (a value is an outlier if it is below Q1 − 1.5×IQR or above Q3 + 1.5×IQR).

# In[35]:


import numpy as np
import statistics

prices = [499, 650, 720, 800, 850, 900, 950, 1100, 1200, 9999]

q1 = np.percentile(prices, 25)
q3 = np.percentile(prices, 75)
iqr = q3 - q1
lower_limit = q1 - 1.5 * iqr
upper_limit = q3 + 1.5 * iqr

print("Mean:", np.mean(prices))
print("Median:", np.median(prices))
print("Sample standard deviation:", round(statistics.stdev(prices), 2))
print("Q1:", q1, "| Q3:", q3, "| IQR:", iqr)
print("Outlier limits:", lower_limit, "to", upper_limit)
print("Outliers:", [p for p in prices if p < lower_limit or p > upper_limit])


# ### Assignment 3: Data types
# **Aim:** Convert text columns to the correct numeric and datetime types and handle bad values.

# In[36]:


import pandas as pd

messy = pd.DataFrame({
    "price": ["1200", "850", "abc", "2300"],
    "quantity": ["2", "1", "3", "x"],
    "order_date": ["2026-04-01", "2026-04-05", "not a date", "2026-04-10"],
})
print("Before conversion:")
print(messy.dtypes)

messy["price"] = pd.to_numeric(messy["price"], errors="coerce")
messy["quantity"] = pd.to_numeric(messy["quantity"], errors="coerce")
messy["order_date"] = pd.to_datetime(messy["order_date"], errors="coerce")

print()
print("After conversion (bad values become missing):")
print(messy)
print(messy.dtypes)


# ### Assignment 4: Data manipulation
# **Aim:** Filter, sort, create a column, merge two tables and group.

# In[37]:


import pandas as pd

customers = pd.DataFrame({
    "customer_id": ["C1", "C2", "C3", "C4"],
    "name": ["Aarav", "Diya", "Rohan", "Meera"],
    "city": ["Pune", "Mumbai", "Pune", "Delhi"],
})
orders = pd.DataFrame({
    "customer_id": ["C1", "C1", "C2", "C3", "C3", "C3"],
    "amount": [1200, 800, 4500, 300, 700, 1500],
})

merged = orders.merge(customers, on="customer_id")
merged["amount_with_gst"] = (merged["amount"] * 1.18).round(2)

print("Merged table:")
print(merged)
print()
print("Orders above 1000, sorted high to low:")
print(merged[merged["amount"] > 1000].sort_values("amount", ascending=False)[["name", "amount"]])
print()
print("Total amount per city:")
print(merged.groupby("city")["amount"].sum())


# ### Assignment 5: Basic data analysis on the project dataset
# **Aim:** Answer three business questions from the cleaned dataset.

# In[38]:


df_clean = pd.read_csv("data/ecommerce_customers_clean.csv")

df_clean["Age Group"] = pd.cut(df_clean["Age"], bins=[17, 30, 45, 60], labels=["18-30", "31-45", "46-60"])

print("Q1. Average total spend by age group:")
print(df_clean.groupby("Age Group", observed=True)["Total Spend"].mean().round(2))
print()
print("Q2. Average browsing hours by customer category:")
print(df_clean.groupby("Customer Category")["Browsing Hours"].mean().round(2))
print()
print("Q3. Gender split of High Value customers:")
print(df_clean[df_clean["Customer Category"] == "High Value"]["Gender"].value_counts())


# **Interpretation:** Spending is similar across age groups (₹14,703 to ₹16,008), matching the near-zero age correlation. High Value customers browse about 11.5 hours a week against 3.7 hours for Low Value customers. More High Value customers are female (20 vs 13), but with only 33 customers this small difference could easily be chance and should not be generalised.

# ## End of notebook
# All outputs above were produced by running this notebook.
