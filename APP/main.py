import streamlit as st
from langchain_community.document_loaders import WebBaseLoader

from APP.Chains import Chain
from APP.portfolio import Portfolio
from APP.utils import clean_text


def create_streamlit_app(llm, portfolio, clean_text):

    st.title(" COLD EMAIL GENERTAOR")
    url_input = st.text_input("Enter a URL:", value = "https://careers.nike.com/software-engineer-iii-itc/job/R-71714")
    submit_button = st.button("Submit")

    if submit_button:
        try:
            loader = WebBaseLoader([url_input])
            data = clean_text(loader.load().pop().page_content)
            portfolio.load_portfolio()
            jobs = llm.extract_jobs(data)
            for job in jobs:
                skills =job.get('skills', [])
                links = portfolio.query_links(skills)
                email = llm.write_email(job, links)
                st.code(email, language="markdown")
        except Exception as e:
            st.error(f"An Error occured: {e}")

if __name__ == "__main__":
    chain =Chain()
    portfolio = Portfolio()
    st.set_page_config(layout="wide", page_title="COLD EMAIL GENERATOR")
    create_streamlit_app(chain,portfolio, clean_text)

