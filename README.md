# 🧹 Pandas Cleaning Mini Project

A small yet practical **data cleaning project** built with **Python** and **Pandas**.  
The goal of this project is to simulate a real-world data preprocessing workflow — starting from a messy dataset and ending with a clean, well-structured version ready for analysis.

---

## 📂 Project Structure

<pre>
pandas-cleaning-mini-project/
│
├── data/
│ ├── customers_raw.csv # Raw, messy dataset
│ └── customers_cleaned.csv # Cleaned & processed dataset
│
├── src/
│ └── main.py # Main cleaning pipeline
│
└── README.md # Project documentation
<pre>


---

## ⚙️ Features & Workflow

### 🔸 1. Load & Explore
- Load raw dataset with `pandas`
- Explore shape, info, and statistics

### 🔸 2. Handle Missing Data
- Summarize missing values (`isna`, `sum`, `mean`)
- Remove fully duplicated rows
- Fill or drop null values for key columns

### 🔸 3. Clean Data Types & Text
- Convert numeric columns (`age`, `total_spent`) to proper `float` types  
- Parse `datetime` columns (`signup_date`, `last_purchase`)  
- Normalize string formatting (`strip`, `title`, etc.)
- Standardize categorical/boolean values (`is_active`, `favorite_category`)

### 🔸 4. Feature Engineering
- Add derived fields:
  - `age_group`
  - `has_made_purchase`
  - `is_high_value_customer`
  - `customer_tenure_days`
- Export the final cleaned dataset

---

## 🧠 Tech Stack

- **Python 3.12+**
- **Pandas**
- **Pathlib**
- **Git / GitHub**

---

## 🚀 How to Run

```bash
# Clone this repository
git clone https://github.com/tcdn7/6-Pandas-cleaning-mini-project.git
cd pandas-cleaning-mini-project

# (Optional) Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install pandas

# Run the main script
python src/main.py


🧾 Example Output

Sample of engineered features:

customer_id	age	age_group	total_spent	is_high_value_customer	has_made_purchase	customer_tenure_days
1	        25	18-25	    350.5       False	                True	            421
5	        42	36-50	    560.0       True	                True	            685
9	        28	26-35	    430.75      False	                True	            1520


💡 Author

👤 Tacdin Özmen
💻 Data Science & Python Enthusiast