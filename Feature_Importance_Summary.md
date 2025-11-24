#  Feature Importance Summary (SHAP Analysis)

This report summarizes the feature importance for the LSTM-based energy consumption forecasting model using SHAP (SHapley Additive exPlanations).

---

##  1. Global Feature Importance (SHAP Summary Plot)

The SHAP summary plot shows how much each input feature contributes to the model’s predictions across the entire test dataset.

### **Top Important Features**
1. Lag_1

The previous day's energy consumption is the most influential factor and helps the model learn short-term temporal dependencies.

2. Temperature

Changes in temperature significantly affect energy consumption, reflecting increased usage for heating or cooling.

3. Humidity

Humidity plays a moderate role, indicating a link between weather conditions and energy use patterns.
Lag_2

Consumption from two days ago provides useful context for capturing trends and recurring patterns.

Pressure

While less influential than the first four, air pressure shows a mild association with changes in energy demand, possibly signifying underlying weather effects.
 **Plot:**  
![SHAP Summary Plot](shap_summary_plot.png)

---

##  2. Local Explanation (SHAP Force Plot)

A SHAP force plot shows why the model made a specific prediction for one example (sample *i* from the test set).  
It highlights features pushing the prediction **higher (red)** or **lower (blue)**.

 **Plot:**  
![SHAP Force Plot](shap_force_plot.png)

---

##  3. Interpretation Summary

- **Lag-based features dominate**, meaning past consumption trends are the strongest predictors.  
- **Weather features** (temperature, humidity) also contribute but less compared to lag features.  
- The **model is behaving logically**-following real-world energy usage patterns.  
- SHAP confirms that the LSTM model is not learning noise and is focusing on meaningful signals.

---

##  4. Files Used

- shap_summary_plot.png`
- force_plot_sample.png`
- Notebook: LSTM_SHAP_Forecasting.ipynb`

---

## Conclusion

SHAP analysis provides clear and consistent explainability for the LSTM model.  
This feature importance summary helps validate that the model is learning correct patterns and making stable predictions.

