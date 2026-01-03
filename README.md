# 🧬 MedTrialX - AI-Driven Clinical Trial Optimization

> An intelligent platform that matches patients with clinical trials and predicts dropout risk using machine learning.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

- 🎯 **Smart Patient-Trial Matching** - Automated eligibility scoring based on age and medical conditions
- 📊 **Risk Prediction** - ML-powered dropout risk assessment using Random Forest
- 📈 **Interactive Visualizations** - Beautiful charts and gauges powered by Plotly
- 🎨 **Modern UI** - Clean, professional interface with intuitive navigation
- 📱 **Responsive Design** - Works seamlessly across different screen sizes

## 🖼️ Screenshots

The platform features:
- Real-time eligibility scoring with visual indicators
- Comprehensive patient and trial detail views
- Risk factor analysis with actionable insights
- Interactive gauge charts and comparative visualizations

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/medtrialx.git
   cd medtrialx
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate sample data and train the model**
   ```bash
   jupyter notebook model.ipynb
   ```
   Run all cells to create `patients.csv`, `trials.csv`, and `risk_model.pkl`

4. **Launch the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 📦 Project Structure

```
medtrialx/
│
├── app.py                 # Main Streamlit application
├── model.ipynb           # Model training notebook
├── requirements.txt      # Python dependencies
│
├── patients.csv          # Patient dataset (generated)
├── trials.csv            # Clinical trials dataset (generated)
└── risk_model.pkl        # Trained ML model (generated)
```

## 🔧 Technologies Used

| Technology | Purpose |
|------------|---------|
| **Streamlit** | Web application framework |
| **Plotly** | Interactive visualizations |
| **scikit-learn** | Machine learning (Random Forest) |
| **Pandas** | Data manipulation |
| **NumPy** | Numerical computing |
| **Joblib** | Model serialization |

## 📊 How It Works

### 1. Eligibility Scoring
The system calculates a match score (0-100%) based on:
- **Age Range Match** (50 points) - Patient age within trial limits
- **Condition Match** (50 points) - Patient condition matches target condition

### 2. Dropout Risk Prediction
Random Forest classifier analyzes:
- Patient age
- Number of prior trials participated
- Returns risk level: High Risk or Low Risk

### 3. Visual Analysis
Interactive dashboards display:
- Eligibility breakdown with gauge charts
- Match criteria with color-coded indicators
- Risk factor warnings
- Patient and trial comparison visualizations

## 📝 Usage Example

```python
# Select a patient and trial from the dropdown menus
# The system automatically:
# 1. Calculates eligibility score
# 2. Predicts dropout risk
# 3. Displays detailed analysis with recommendations
```

## 🎯 Key Metrics

- **Eligibility Score**: 0-100% match percentage
- **Dropout Risk**: Binary classification (High/Low)
- **Risk Factors**: Contextual warnings based on age and history

## 🔮 Future Enhancements

- [ ] Integration with real clinical trial databases
- [ ] Advanced ML models (XGBoost, Neural Networks)
- [ ] Multi-factor eligibility criteria
- [ ] Patient notification system
- [ ] Report generation and export
- [ ] Historical analysis and trends
- [ ] API endpoints for integration

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## ⚠️ Important Note

This is a **demonstration project** using synthetic data. For production use with real patient data:
- Ensure HIPAA compliance
- Implement proper authentication and authorization
- Use encrypted databases
- Conduct thorough testing and validation
- Consult with medical and legal professionals

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@TejasKrishnaAS](https://github.com/Tejas-007-11/)
- LinkedIn: [Tejas Krishna A S](https://www.linkedin.com/in/tejas-krishna-a-s-6b2970256/)

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Visualizations powered by [Plotly](https://plotly.com/)
- ML capabilities from [scikit-learn](https://scikit-learn.org/)

---

<p align="center">Made with ❤️ for better healthcare outcomes</p>

<p align="center">
  <a href="#-features">Features</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-technologies-used">Technologies</a> •
  <a href="#-contributing">Contributing</a>
</p>