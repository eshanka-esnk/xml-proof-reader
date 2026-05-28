from dotenv import load_dotenv
from langchain_core.runnables import RunnableSerializable
from langchain_core.output_parsers import StrOutputParser
from typing import Callable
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

def analyser() -> Callable[[str, str], str]:
    retriever = get_retriever()
    llm = get_llm()
    prompt = get_prompt_template()
    chain = get_annotation_chain(retriever, llm, prompt)
    
    def analyse(text: str, lang: str = "en") -> str:
        result = chain.invoke({"text": text, "lang": lang})
        return clean_llm_output(result)
        
    return analyse