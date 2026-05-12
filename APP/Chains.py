import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()

os.getenv("GROQ_API_KEY")

class Chain:
    def __init__(self):
        self.llm = ChatGroq( temperature=0,groq_api_key='',model_name="llama-3.3-70b-versatile")

    def extract_jobs(self, cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED TEXT FROM WEBSITE:
            {page_Data}
            ###INSTRUCTION:
            The scraped text is from the career's page of a website.
            your job is to extract the job postings and return them in JSON format containing the following keys: 'role', 'experience', 'skills' and 'description'.
            Only return valid JSON.
            ### VALID JSON (NO PREAMBLE):
            """
        )

        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke(input={"page_Data": cleaned_text})
        try:
            json_parser = JsonOutputParser()
            res = json_parser.invoke(res.content)
        except:
            raise OutputParserException("Context too big.Unable to parse jobs.")
        return res if isinstance(res, list) else [res]

    def write_email(self, job, links):
        prompt_email = PromptTemplate.from_template(
            """
               {job_description}
    
               ### INSTRUCTION:
               You are Poovithal, a business devolopment executive at abc. abc is an AI & software consulting company.Consulting
               company dedicated to the seamless integration of business processes through automated tools.
               Over our experience, we have empowered numerous enterprises with tailored solutions for 
               process optimization, cost reduction, and heightened overall efficiency.
               Your job is to write a cold email to the client regarding the job mentioned above describing the capability
               in fulfilling their needs.
               Also add the most relevant ones from the following links to showcase abc's portfolio : {link_list}
               Remember you are Poovithal , BDE at abc
               Do not provide a preamble
               ### EMAIL (NO PREAMBLE):
    
               """

        )

        chain_email = prompt_email | self.llm
        res = chain_email.invoke(input={"job_description": str(job), "link_list": links})
        return res.content

if __name__ == "__main__":
    print(os.getenv("GROQ_API_KEY"))