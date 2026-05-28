from dotenv import load_dotenv
from langchain_core.runnables import RunnableSerializable
from langchain_core.output_parsers import StrOutputParser
from src.app.helpers.chain_helpers import get_retriever, get_llm, get_prompt_template, format_docs, clean_llm_output


load_dotenv()

def get_annotation_chain(retriever, llm, prompt) -> RunnableSerializable:
    chain = (
        {
            "context": (lambda x: x["text"]) | retriever | format_docs, 
            "text": lambda x: x["text"], 
            "lang": lambda x: x["lang"]
        } 
        | prompt 
        | llm 
        | StrOutputParser()
    )
    return chain

def analyze_text(text: str, lang: str = "en") -> str:
    chain = get_annotation_chain(get_retriever(), get_llm(), get_prompt_template())
    result = chain.invoke({"text": text, "lang": lang})
    return clean_llm_output(result)