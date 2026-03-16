🌾 Crop Yield Prediction System (Django + Machine Learning)

📌 Project Overview

The **Crop Yield Prediction System** is a web-based machine learning application developed using **Python, Django, and Scikit-learn**. The system predicts the expected crop yield based on important agricultural factors such as soil nutrients, temperature, humidity, and soil pH.

The goal of this project is to assist farmers, agricultural researchers, and decision-makers in estimating crop yield using data-driven insights.

🎯 Objectives
The main objectives of this project are:
* To develop a machine learning model capable of predicting crop yield.
* To deploy the model using a Django web application.
* To allow users to input agricultural parameters through a user-friendly interface.
* To display the predicted crop yield instantly.

🧠 Machine Learning Model
The machine learning model was trained using agricultural data containing important features such as:
* Nitrogen (N)
* Phosphorus (P)
* Potassium (K)
* Temperature
* Humidity
* Soil pH
These features were used to train a regression model capable of predicting crop yield.
The trained model was then saved as a **`.pkl` file** and integrated into the Django application.

🏗 System Architecture
The system consists of three main components:
### 1️⃣ Machine Learning Model
* Built using **Python and Scikit-learn**
* Trained on crop and soil datasets
* Exported as a **Pickle (.pkl) file**

### 2️⃣ Django Backend

The Django framework is used to:

* Load the trained machine learning model
* Handle user input
* Process prediction requests
* Return prediction results

### 3️⃣ Web Interface

The frontend provides a simple form where users input the required agricultural parameters.

⚙️ Technologies Used
Programming Language
* Python
Framework
* Django
Machine Learning
* Scikit-learn
* NumPy
* Joblib / Pickle
Frontend
* HTML
* CSS
* Bootstrap
🔮 Future Improvements
* Add more agricultural features (rainfall, soil type)
* Use larger datasets for improved model accuracy
* Deploy the application to cloud platforms
* Add data visualization dashboards
* Build a mobile-friendly interface
Developed as a **Machine Learning Deployment Project using Django**
