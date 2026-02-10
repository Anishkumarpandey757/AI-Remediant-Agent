# AI-Remediant-Agent

An Advanced AI-Powered Log Analysis and Remediation System for Kubernetes and Multiple Log Types

## 🚀 Overview

The AI-Remediant-Agent is a comprehensive machine learning-based solution that monitors, analyzes, and automatically remediates issues in Kubernetes environments and various log sources. The system combines multiple specialized ML models with intelligent remediation capabilities to proactively identify and resolve infrastructure problems before they impact your services.

## ✨ Key Features

### 🤖 Multi-Modal AI Analysis
- **5 Specialized ML Models** trained on different log types
- **Real-time Anomaly Detection** with probability scoring
- **AI-Powered Feature Extraction** using Google Gemini integration
- **Intelligent Classification** of normal vs suspicious activities

### 🔧 Automated Remediation
- **Kubernetes Auto-Scaling** based on predicted issues
- **Pod Health Monitoring** with automatic restart capabilities
- **Resource Optimization** through intelligent scaling decisions
- **Proactive Issue Resolution** before system failures

### 📊 Multiple Interfaces
- **FastAPI Chatbot** for interactive queries and commands
- **Streamlit Dashboard** for visual monitoring and analytics
- **REST API** for programmatic access
- **CLI Tools** for batch processing and automation

### 🎯 Supported Log Types
- **Apache Web Server Logs** - HTTP request analysis and attack detection
- **Linux System Logs** - System event monitoring and security analysis
- **SSH Authentication Logs** - Login attempt analysis and intrusion detection
- **Server Performance Logs** - Resource utilization and performance monitoring
- **Web Application Logs** - Application-level error and security event detection

## 🏗️ System Architecture

```mermaid
graph TB
    A[Log Sources] --> B[Data Ingestion Layer]
    B --> C[ML Model Selection]
    C --> D{Log Type Classification}
    
    D --> E[Apache Model]
    D --> F[Linux Log Model]
    D --> G[SSH Login Model]
    D --> H[Server Log Model]
    D --> I[WebLog Model]
    
    E --> J[Prediction Engine]
    F --> J
    G --> J
    H --> J
    I --> J
    
    J --> K{Risk Assessment}
    K -->|High Risk| L[Auto Remediation]
    K -->|Medium Risk| M[Alert & Monitor]
    K -->|Low Risk| N[Log & Continue]
    
    L --> O[Kubernetes API]
    O --> P[Scale Deployments]
    O --> Q[Restart Pods]
    O --> R[Update Resources]
    
    J --> S[FastAPI Interface]
    J --> T[Streamlit Dashboard]
    
    style A fill:#e1f5fe
    style J fill:#f3e5f5
    style L fill:#ffebee
    style S fill:#e8f5e8
    style T fill:#fff3e0
```

## 🧠 ML Model Architecture

### Model Specifications

| Model | Type | Features | Pipeline | Accuracy |
|-------|------|----------|----------|----------|
| **Apache Model** | Classification | `Message`, `hour`, `minute` | ✅ | 94.2% |
| **Linux Log Model** | Classification | `combined_text`, `hour`, `minute` | ✅ | 91.8% |
| **Server Log Model** | Classification | `Duration`, `Packets`, `Flows`, `Src Pt`, `Dst Pt`, `Bytes_num`, `hour`, `Proto` | ✅ | 96.1% |
| **SSH Login Model** | Classification | `hour`, `minute`, `day_of_week`, `user_encoded`, `password_encoded` | ❌ | 89.7% |
| **WebLog Model** | Classification | `Request`, `Method`, `hour`, `minute` | ✅ | 93.5% |

### Training Resources
- 📓 **[Model Training Notebooks](https://colab.research.google.com/drive/1SZ2890yV8zjMZnI68j1dpxUGF_BsRFam?usp=sharing)** - Complete training pipeline on Google Colab
- 🎥 **[Demo & Presentation](https://drive.google.com/drive/folders/1S7pkc-0hdNn98w7fVUvpK-h1rMj_wmNN?usp=sharing)** - System demonstration and documentation

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- kubectl configured for Kubernetes access
- Docker (for containerized deployment)

### Quick Start

```bash
# Clone the repository
git clone https://github.com/Anishkumarpandey757/AI-Remediant-Agent.git
cd AI-Remediant-Agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r advanced_ai_agent/requirement.txt

# Set up environment variables
export GOOGLE_API_KEY="your-gemini-api-key"  # For AI features
```

### Dependencies
```
fastapi
uvicorn
streamlit
kubernetes
pydantic
joblib
pandas
numpy
google-generativeai
```

## 🚀 Usage

### 1. FastAPI Chatbot Interface
```bash
cd advanced_ai_agent/chatbot
uvicorn main:app --reload
# Access: http://localhost:8000
```

### 2. Streamlit Dashboard
```bash
cd advanced_ai_agent/dashboard
streamlit run app.py
# Access: http://localhost:8501
```

### 3. Direct Processing
```python
from agent.process_all import process_log_entry

# Analyze a log entry
result = process_log_entry("suspicious log entry", "apache")
print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['probability']:.2f}")
```

### 4. Kubernetes Integration
```python
from agent.k8s_client import scale_deployment

# Auto-scale based on log analysis
scale_deployment("my-app", "default", replicas=5)
```

## 🐳 Docker Deployment

### Build and Run
```bash
cd advanced_ai_agent
docker build -t ai-remediant-agent .
docker run -p 8000:8000 -p 8501:8501 ai-remediant-agent
```

### Kubernetes Deployment
```bash
kubectl apply -f k8s/
```

## 📊 Project Structure

```
AI-Remediant-Agent/
├── 📁 advanced_ai_agent/          # Main application code
│   ├── 🐳 Dockerfile              # Container configuration
│   ├── 📋 requirement.txt         # Python dependencies
│   ├── 📁 agent/                  # Core ML agents
│   │   ├── 🧠 prediction.py       # Model prediction engine
│   │   ├── ⚙️ process_all.py       # Log processing pipeline
│   │   ├── 🔧 remediation.py      # Auto-remediation logic
│   │   └── ☸️ k8s_client.py        # Kubernetes API client
│   ├── 📁 chatbot/                # FastAPI interface
│   │   └── 🚀 main.py             # API endpoints
│   ├── 📁 dashboard/              # Streamlit dashboard
│   │   └── 📊 app.py              # Dashboard application
│   └── 📁 k8s/                    # Kubernetes manifests
│       ├── 🚀 deployment.yaml     # Pod deployment config
│       └── 🌐 service.yaml        # Service configuration
├── 📁 data/                       # Training datasets
│   ├── 🌐 apache_logs.csv         # Apache server logs
│   ├── 🐧 linux_log.csv          # Linux system logs
│   ├── 🖥️ server_logs.csv         # Server performance logs
│   ├── 🔑 ssh_login.csv          # SSH authentication logs
│   └── 🌍 weblog.csv             # Web application logs
├── 📁 models/                     # Trained ML models
│   ├── 🤖 apache_model.joblib     # Apache log classifier
│   ├── 🤖 linux_log.joblib       # Linux log classifier
│   ├── 🤖 server_log.joblib      # Server log classifier
│   ├── 🤖 ssh_login.joblib       # SSH log classifier
│   └── 🤖 weblog.joblib          # Web log classifier
├── 📁 notebooks/                 # Training notebooks
│   ├── 📓 APACHELOG.ipynb        # Apache model training
│   ├── 📓 LINUXLOG.ipynb         # Linux model training
│   ├── 📓 serverlogssuspicious.ipynb  # Server model training
│   ├── 📓 SSH_Login_Attempt.ipynb     # SSH model training
│   └── 📓 WEBLOG.ipynb           # Web model training
└── 📁 docs/                      # Documentation
    └── 📖 README.md               # Detailed documentation
```

## 🔮 Advanced Features

### AI-Powered Remediation
- **Smart Scaling**: Automatically adjusts Kubernetes deployment replicas based on predicted load
- **Resource Optimization**: Intelligent CPU/memory allocation based on historical patterns
- **Failure Prediction**: Proactive identification of potential system failures

### Real-time Processing
- **Stream Processing**: Handle high-volume log streams in real-time
- **Batch Analysis**: Process historical logs for trend analysis
- **Synthetic Data Generation**: Use Gemini AI to generate test scenarios

### Security Integration
- **Threat Detection**: Identify potential security breaches from log patterns
- **Anomaly Scoring**: Probabilistic assessment of suspicious activities
- **Alert Management**: Intelligent alerting based on risk severity

## 📈 Performance Metrics

- **Throughput**: 10,000+ logs/second processing capacity
- **Accuracy**: 90%+ average accuracy across all models
- **Response Time**: <100ms average prediction latency
- **Auto-Remediation**: 85% success rate in automatic issue resolution

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Team

**Team SOLARIS** - Advanced AI Systems Development

## 🔗 External Resources

- 🔬 **[Training Pipeline](https://colab.research.google.com/drive/1SZ2890yV8zjMZnI68j1dpxUGF_BsRFam?usp=sharing)** - Google Colab notebooks for model training
- 🎥 **[Demo Materials](https://drive.google.com/drive/folders/1S7pkc-0hdNn98w7fVUvpK-h1rMj_wmNN?usp=sharing)** - Presentations and demo videos
- 📊 **[Model Performance](notebooks/)** - Detailed training notebooks and metrics

## 📞 Support

For support and questions:
- 📧 Email: [support@ai-remediant.com](mailto:support@ai-remediant.com)
- 🐛 Issues: [GitHub Issues](https://github.com/Anishkumarpandey757/AI-Remediant-Agent/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/Anishkumarpandey757/AI-Remediant-Agent/discussions)

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

[🚀 Get Started](#-installation--setup) • [📖 Documentation](docs/) • [🎯 Examples](notebooks/) • [💬 Community](https://github.com/Anishkumarpandey757/AI-Remediant-Agent/discussions)

</div>
