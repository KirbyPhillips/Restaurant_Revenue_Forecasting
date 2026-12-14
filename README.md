
### Restaurant Revenue Forecasting

*Know tomorrow's revenue before the doors open.*

---
An end-to-end machine learning prototype that forecasts daily restaurant revenue using historical sales patterns and business conditions. Linear Regression achieved an MAE of €158.03 and an R² of 0.69 on a synthetic test dataset.

View the  [Live Application](https://kirbyphillips-doner-revenue-forecasting-project-appapp-novy7m.streamlit.app/).

---
### Business problem

Restaurant owners need to anticipate daily revenue when planning staffing, purchasing and opening hours.

Revenue can fluctuate with weekday patterns, seasonality, weather, public holidays and promotional activity. Without a forecasting approach, estimating expected daily sales can be difficult.

The objective was to develop a machine learning prototype that uses historical revenue and planned business conditions to estimate daily restaurant revenue.

---
### The Forecasting Pipeline

I developed an end-to-end forecasting pipeline using Python and scikit-learn, with an interactive Streamlit application for generating revenue predictions.

![Restaurant Revenue Forecasting Pipeline](screenshots/the_forecasting_pipeline.png)

<!--
| Step | What happens |
|---|---|
| Data generation | Creates synthetic daily restaurant sales data. |
| Exploration | Analyses revenue patterns and relationships between business variables. |
| Feature engineering | Creates historical revenue features using lag and rolling calculations. |
| Model development | Trains and compares Baseline, Linear Regression and Random Forest models. |
| Evaluation | Compares predictive performance using MAE, RMSE and R². |
| Deployment | Integrates the selected model into an interactive Streamlit application. |

The application allows users to select a forecast date, adjust business conditions and generate a daily revenue estimate alongside historical revenue context.

**Stack:** Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Joblib and Streamlit.

**Tools:** VS Code, Git, GitHub and Streamlit Community Cloud.
-->

---
### Model Performance & Business Impact

Three models were evaluated using the same synthetic test dataset. Linear Regression delivered the strongest overall performance.

| Model | MAE (€) | RMSE (€) | R² |
|---|---:|---:|---:|
| Baseline | 205.90 | 262.84 | 0.46 |
| Linear Regression | **158.03** | **200.09** | **0.69** |
| Random Forest | 165.80 | 215.21 | 0.64 |

**What this means for the business**

- **Revenue planning:** Provides an estimated daily revenue figure to help owners anticipate expected sales.
- **Staffing:** Helps inform staffing requirements based on forecasted trading performance.
- **Purchasing:** Provides additional context when planning stock and inventory requirements.
- **Operational planning:** Allows owners to consider expected revenue alongside promotions, weather and opening hours.

**Forecast reliability:** The model's average absolute prediction error was €158.03. It also showed an average underestimation of €74.56 across the test dataset.

**What this means for the business:** The forecasts provide a useful starting point for daily staffing and purchasing decisions, while highlighting the need to allow for prediction errors. The model also tended to underestimate revenue, meaning owners should be cautious about planning around the forecast as an exact figure.

---
### Technical Challenges

#### Historical features without data leakage

Revenue lag features and rolling averages were created using previous observations only. This ensured future revenue information was not introduced into the model inputs.

#### Preserving the time sequence

An 80/20 chronological split was used instead of random sampling. The model was trained on earlier observations and evaluated on later dates.

#### Selecting the right model

Baseline, Linear Regression and Random Forest were evaluated against the same test dataset. Linear Regression achieved the strongest results across the three evaluation metrics.

#### Forecasting with historical dependencies

The application uses previous revenue observations to generate one-day-ahead forecasts. This makes historical data an essential part of the forecasting process.

---
### Scope & Limitations

The dataset is synthetically generated and does not contain actual restaurant sales records. Evaluation results therefore demonstrate performance on the synthetic test data, not validated real-world forecasting accuracy.

The prototype currently supports one-day-ahead forecasting and does not integrate with live Point of Sale systems.

---
### Future Iterations

- **Real sales data integration:** Replace synthetic data with actual restaurant sales records to train and validate the model against real trading performance.
- **Extended forecasting horizon:** Develop multi-day and weekly forecasts to support forward planning.
- **Automated data integration:** Connect to live Point of Sale (POS) systems to retrieve sales data and reduce manual input.
- **Model improvement:** Explore additional features, alternative algorithms and regular retraining to improve forecasting accuracy.

<!--
## The full case study

The detailed technical walkthrough is maintained separately, covering the complete development process, exploratory analysis, feature engineering, model evaluation and implementation.
-->

## About me

I'm a freelance Machine Learning Data Scientist specialising in predictive modelling and customer analytics.

[LinkedIn](https://www.linkedin.com/in/kirbyphillips) | [GitHub](https://github.com/KirbyPhillips) | [Live Application](https://kirbyphillips-doner-revenue-forecasting-project-appapp-novy7m.streamlit.app/)


---
### Model Performance

| Value | What it is |
|---|---|
| €158.03 | Mean Absolute Error (MAE) |
| 10.62% | Mean Absolute Percentage Error (MAPE) |
| 0.69 | R² score |
| 80/20 | Chronological training and test split |

---


---



---

