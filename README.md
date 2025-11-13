# AI in Software Engineering - Week 4 Assignment

## Project Overview
This repository contains a comprehensive assignment evaluating AI applications in software engineering through theoretical analysis, practical implementation, and ethical reflection.

## Assignment Components

### Part 1: Theoretical Analysis (30%)
- Short answer questions on AI-driven development tools
- Case study analysis on AIOps and DevOps automation

### Part 2: Practical Implementation (60%)
- **Task 1**: AI-Powered Code Completion
- **Task 2**: Automated Testing with Selenium
- **Task 3**: Predictive Analytics for Resource Allocation

### Part 3: Ethical Reflection (10%)
- Discussion on bias mitigation and fairness in AI models

### Bonus: Innovation Challenge (+10%)
- Proposal for novel AI tool in software engineering

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git
- Web browser (Chrome/Firefox) for Selenium testing

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Tracyann7/wk-4-AI.git
cd wk-4-AI
```

2. **Create a virtual environment (recommended)**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Install Jupyter Notebook extensions (optional)**
```bash
jupyter notebook --generate-config
```

## Running the Project

### Task 1: Code Completion
```bash
cd part2_practical/task1_code_completion
python manual_implementation.py
python ai_suggested_code.py
```

### Task 2: Automated Testing
```bash
cd part2_practical/task2_automated_testing
python login_test.py
```

### Task 3: Predictive Analytics
```bash
cd part2_practical/task3_predictive_analytics
jupyter notebook predictive_model.ipynb
```

## Project Structure
```
wk-4-AI/
├── part1_theoretical/          # Theoretical questions and case study
├── part2_practical/            # Practical implementations
│   ├── task1_code_completion/
│   ├── task2_automated_testing/
│   └── task3_predictive_analytics/
├── part3_ethical/              # Ethical reflection
├── bonus/                      # Innovation proposal
├── report/                     # Final report
└── requirements.txt            # Python dependencies
```

## Technologies Used
- **Languages**: Python 3.x
- **ML Libraries**: Scikit-learn, Pandas, NumPy
- **Testing**: Selenium WebDriver
- **Data Visualization**: Matplotlib, Seaborn
- **Development**: Jupyter Notebook

## Author
Tracy - Week 4 AI Assignment

## License
Educational purposes only
