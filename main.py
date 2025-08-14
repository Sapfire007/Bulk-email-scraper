import re
import streamlit as st
import pandas as pd

st.title("Email Scraper & Username Extractor")

text_data = st.text_area("Paste the text containing emails:")

if st.button("Extract Emails"):
    if text_data.strip():
        pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
        emails = re.findall(pattern, text_data)

        emails = sorted(set(emails))

        data = []
        
        for email in emails:
            username_full, domain = email.split("@", 1)
            username = username_full.split(".", 1)[0]
            data.append({"Username": username, "Full username": username_full, "Email": email, "Domain": domain})

        df = pd.DataFrame(data)

        st.dataframe(df)

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Download CSV", csv, "emails.csv", "text/csv")
    else:
        st.warning("Please paste some text containing emails.")