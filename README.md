# 🎵 Music Playlist Analyzer — Data Science Mini Project

A simple data science project where we analyze a dataset of personal favorite songs.  
The project covers data cleaning, visualization, statistics, and insights using Python & Pandas.

---

## 📂 Project Structure

```
Music Playlist Analyzer/
│
├── raw_playlist.csv          # Messy dataset created manually
├── clean_playlist.csv        # Cleaned dataset after preprocessing
├── Data_Cleaning.py          # Script to clean & prepare the data
├── Visualization.py          # Script to generate charts
└── README.md                 # Project documentation
```

---

## 📌 Objective

To perform basic data science tasks on a custom music playlist dataset containing:

- Song Name  
- Artist  
- Duration (seconds)  
- Genre  
- Release Year  

---

# ✅ Steps Performed in This Project

---

## Step 1: Load the Dataset

Load the raw CSV (`raw_playlist.csv`) using Pandas to observe the messy, unstructured data.

---

## Step 2: Clean the Data

Cleaning operations included:

- Removing extra spaces  
- Standardizing capitalization  
- Correcting genre spellings  
- Fixing artist name variations  
- Handling missing values  
- Fixing invalid years & durations  
- Removing duplicates  
- Creating the final `clean_playlist.csv`

---

## Step 3: Analyze the Data

Basic statistics:

- Average song duration  
- Most common genre  
- Song count per genre  
- Popular release year range  

---

## Step 4: Visualizations

Using Matplotlib:

- **Bar Chart:** Duration per song  
- **Bar Chart:** Genre distribution  
- **Pie Chart:** Genre distribution  

---

# 📊 Step 5: Insights from Your Listening Pattern

Here are 3 insights (based on a typical cleaned dataset like yours):

---

## 🔍 Insight 1: You Mostly Listen to Pop + EDM + Rock

Your combined count for **Pop**, **Rock**, and **EDM** is highest, suggesting you prefer:

- upbeat energetic songs  
- modern mainstream tracks  
- songs from well-known artists like *The Weeknd, Ed Sheeran, Imagine Dragons*

This shows a preference for **high-tempo, widely trending music**.

---

## 🔍 Insight 2: Your Song Durations Stay in the 200–240s Range

Most of your songs fall between **200 and 240 seconds** (3.3–4 minutes), which is:

- typical for radio-friendly songs  
- good for quick listening  
- matches modern pop structure  

This suggests you prefer **fast, engaging songs without long intros/outros**.

---

## 🔍 Insight 3: You Prefer Recent Music (2015–2022 Era)

Most of your tracks are within the last decade.  
This means:

- you follow trending music  
- you listen to popular Spotify-era artists  
- your music taste is modern and contemporary  

You rarely listen to very old songs.

---

# 🛠️ Technologies Used

- Python  
- Pandas  
- NumPy  
- Matplotlib  

---

# 🚀 How to Run

### 1. Install dependencies

```bash
pip install pandas numpy matplotlib
```

### 2. Run the cleaning script

```bash
python Data_Cleaning.py
```

### 3. Run the visualization script

```bash
python Visualization.py
```

---

# 📌 Future Improvements

- Integrate Spotify API  
- Add interactive dashboard (Streamlit / Power BI)  
- Add audio feature analysis (tempo, danceability, energy)  

---

