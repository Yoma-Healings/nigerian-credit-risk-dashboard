# Streamlit deployment

1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Select **Create app**.
3. Choose `Yoma-Healings/nigerian-credit-risk-dashboard`.
4. Select branch `main` and main file path `app.py`.
5. Select **Deploy**. Streamlit will assign the actual public URL after a successful build.

Only share the URL after deployment succeeds and the dashboard loads correctly.

## Local run
```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard reads only aggregate CSV summaries and chart images from this repository.
