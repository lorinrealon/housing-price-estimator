# House Pricing Estimator

A Streamlit web app that estimates the median house price of a California neighborhood from its median income, median house age, average rooms and bedrooms per house, population, average occupancy per house, latitude, and longitude. It uses a Decision Tree regression model trained on the California Housing dataset (1990 US Census) and includes a tab for exploring the data behind it, with price tiers, average price by income level, and an income vs. price scatter plot.

---

## Business Problem

House prices depend on many factors at once, including income, housing characteristics, and location. This project asks two questions:

1. How accurately can the median house price of a California neighborhood be estimated from census data?
2. Which factors are most closely linked to price?

To answer them, I cleaned the data (removing 145 extreme outliers, about 0.70% of 20,640 neighborhoods), analyzed it with SQL and charts, and compared two regression models.

---

## Key Findings

### Model Results

| Model | MAE | R² |
|---|---|---|
| Linear Regression | 0.495 | 0.651 |
| Decision Tree | 0.462 | 0.677 |

MAE is in units of $100,000, so the Decision Tree's predictions are off by about $46,200 per neighborhood on average, compared with about $49,500 for Linear Regression. It explains about 68% of the variation in price and is the model used in the app.

### Insights

* `MedInc` (median income) is the most important feature in the Decision Tree (importance of 0.660), followed by `AveOccup` (0.134). This agrees with the SQL analysis, where average price rose steadily with income level.
* Average price rises with income and levels off near the dataset's $500,000 price cap, so prices in the highest-income areas are likely understated.
* Among the 10 highest-income neighborhoods, 7 are in the Luxury tier and 2 are in Budget, so income is strongly linked to price but doesn't explain it on its own.

### Limitations

* The data describes neighborhoods, not individual houses, so it can't account for factors like lot size, square footage, or condition.
* The model leaves about 32% of the variation in price unexplained.
* The dataset comes from the 1990 US Census, so the prices are not current.

___

## Screenshot
![House Pricing Estimator Preview](assets/dashboard-preview.png)

---

## Live Demo Link
[House Pricing Estimator](https://housing-price-estimator-lere8emjvulecghllwhvoy.streamlit.app/)

