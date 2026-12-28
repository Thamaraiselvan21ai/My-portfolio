# Thamaraiselvan V - Portfolio

## Run on your computer
    pip install -r requirements.txt
    streamlit run app.py

## Deploy free (Streamlit Community Cloud)
1. Unzip, then upload everything inside `portfolio/` to a new GitHub repository (include the `.streamlit` folder; it may be hidden on your computer).
2. Go to share.streamlit.io, sign in with GitHub, choose **Create app**.
3. Select the repository, branch `main`, main file `app.py`, then **Deploy**.

## Edit
Everything is in `content.py`:
- Project links: fill `"github": ""` and `"demo": ""`
- LinkedIn URL, phone (empty hides it on the site)
- Roadmap status: "Up next", "Planned", "Learning", "Learned"

Replace `assets/photo.jpg` or `assets/resume.pdf` to update them.
Note: the downloadable resume PDF still contains your phone number.
