# Agri Digital Twin: voice (English / Telugu) + Render deployment

## 1. Put the files in your project
Back up your project folder, then copy everything from this zip into it.
Keep your own `pages/` folder (and any other folders it uses) as it is.

    your-project/
      app.py              replaced (same menu and routing, voice added)
      voice_control.py    new
      build_models.py     new
      check_project.py    new
      requirements.txt    new (merge in any extra packages you use)
      render.yaml  .python-version  .gitignore  .streamlit/config.toml
      models/  data/crop_data/     your files, unchanged
      pages/              YOUR folder, not in this zip

## 2. Run on your computer (Python 3.12)
Windows:

    py -3.12 -m venv .venv
    .venv\Scripts\activate

Mac/Linux:

    python3.12 -m venv .venv
    source .venv/bin/activate

Then:

    pip install -r requirements.txt
    python check_project.py
    python build_models.py
    streamlit run app.py

Fix anything `check_project.py` lists before going on. Open http://localhost:8501.

## 3. Test the voice feature
Pick the language in the sidebar, click the microphone, speak, click stop. Allow microphone access.

| English | Telugu |
|---|---|
| open dashboard | డాష్‌బోర్డ్ |
| yield prediction | దిగుబడి అంచనా |
| demand prediction | డిమాండ్ అంచనా |
| sustainability | సుస్థిరత |
| simulation | సిమ్యులేషన్ |
| explainability | వివరణ |
| rainfall 1200 temperature 25 pesticides 100 | వర్షపాతం 1200 ఉష్ణోగ్రత 25 పురుగుమందులు 100 |
| wheat | గోధుమ |

The typed box accepts the same commands.

Values are filled into `st.number_input` / `st.slider` whose label contains rain, temp,
pesticide or yield (or the Telugu word). Crop names are matched against `st.selectbox` options.
If a box does not fill, its label or widget type is different: add the word to `FIELDS`
in `voice_control.py`.

## 4. Push to GitHub

    git init
    git add .
    git commit -m "Add voice commands and Render config"
    git branch -M main
    git remote add origin https://github.com/<your-user>/<your-repo>.git
    git push -u origin main

Model files are not pushed; Render builds them. If you committed them earlier, run
`git rm --cached models/*_model.pkl` and commit. GitHub rejects files over 100 MB, so if
an old commit holds one, start a new repository.

## 5. Deploy on Render
1. Sign in at https://render.com with GitHub.
2. New > Blueprint > choose the repository > Apply (it reads `render.yaml`).

Or New > Web Service and enter:
- Build command: `pip install -r requirements.txt && python build_models.py`
- Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
- Instance type: Free

Free services sleep after 15 minutes without traffic and take about a minute to wake,
so open the link before a demo.

## Troubleshooting
| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | add the package to `requirements.txt`, push again |
| "Ran out of memory" | in `build_models.py` lower `n_estimators` to 20 |
| Microphone does nothing | allow it in the browser; use the https link or localhost |
| "Speech service unreachable" | the free Google recogniser failed or is rate limited; retry or type |
