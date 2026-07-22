
Steps -

Project is created with Python 3.9 and `.venv` is ready.

**Next — create the folder structure.**

In PyCharm terminal:
```bash
mkdir -p assets/dog assets/cat utils
```

```bash
mkdir -p assets/dog assets/cat utils
```

Open `requirements.txt` and paste this:

```
streamlit>=1.35.0
opencv-python>=4.9.0
mediapipe>=0.10.0
Pillow>=10.0.0
numpy>=1.26.0
rembg>=2.0.50
replicate>=0.25.0
requests>=2.31.0
anthropic>=0.25.0
```

Then in terminal:
```bash
pip install -r requirements.txt
```

Yes. Go to [gemini.google.com](https://gemini.google.com) → type each prompt → download the image → save it in the correct folder.

**Dog ears prompt:**
```
two brown dog ears only, cartoon style, isolated, no face, no body, white background, vector art, flat design
```
Save as → `assets/dog/ears.png`

**Dog nose prompt:**
```
cartoon dog nose only, black oval nose, isolated, no face, no body, white background, vector art, flat design
```
Save as → `assets/dog/nose.png`

**Cat ears prompt:**
```
two pointed cat ears only, cartoon style, pink inner ear, isolated, no face, no body, white background, vector art, flat design
```
Save as → `assets/cat/ears.png`

**Cat nose prompt:**
```
cartoon cat nose and whiskers only, pink triangle nose, thin lines, isolated, no face, no body, white background, vector art, flat design
```
Save as → `assets/cat/nose.png`

remove background:
```
https://www.remove.bg
```

Run:
```bash
pip install streamlit opencv-python mediapipe numpy
```


Run:
```bash
streamlit run app.py
```
