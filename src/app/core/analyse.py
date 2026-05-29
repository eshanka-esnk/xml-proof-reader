from dotenv import load_dotenv
from typing import Callable
from src.app.helpers.chain_helpers import get_retriever, get_llm, get_prompt_template, clean_llm_output
from src.app.core.chain import get_chain


load_dotenv()

def analyser() -> Callable[[str, str], str]:
    retriever = get_retriever()
    llm = get_llm()
    prompt = get_prompt_template()
    chain = get_chain(retriever, llm, prompt)
    
    def analyse(text: str, lang: str = "en") -> str:
        result = chain.invoke({"text": text, "lang": lang})
        return clean_llm_output(result)
        
    return analyse