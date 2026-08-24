# Multi Lingual News Translator
🛠 Installation
1. Clone the repository (or download the script)
git clone https://github.com/your-username/news-translator.git
cd news-translator


Or just make sure the file newstranslator.py is in your folder.

2. Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate    # On Windows
source venv/bin/activate # On Mac/Linux

3. Install dependencies
pip install streamlit transformers torch

▶️ Running the App

In the folder containing newstranslator.py, run:

streamlit run newstranslator.py


This will launch the app in your browser at:
📍 http://localhost:8501

📸 Screenshot

(Add a screenshot of your app UI here once it's running)
You can use Windows + Shift + S or macOS Cmd + Shift + 4 to take one.

📂 File Structure
📁 news-translator/
│
├── newstranslator.py        # Main Streamlit app
└── README.md                # Project documentation

✅ Example Usage

Input:

"India's space agency ISRO has successfully launched a new Earth observation satellite..."

Output (English Summary):

"ISRO launched a satellite to monitor environmental changes and support disaster management."

Output (Hindi Translation):

"इसरो ने पर्यावरण परिवर्तनों की निगरानी और आपदा प्रबंधन में सहायता के लिए एक उपग्रह लॉन्च किया है।"

📋 Requirements

Python 3.8+

Streamlit

Transformers

Torch

💡 Future Improvements (optional section)

 Add support for more source languages

 Enable voice input/output

 Deploy online using Streamlit Cloud or Hugging Face Spaces

🙌 Acknowledgements

Meta AI — NLLB Model

Facebook BART — Summarization Model

Streamlit- 
