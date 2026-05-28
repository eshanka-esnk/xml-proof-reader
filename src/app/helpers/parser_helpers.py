import time
from google.genai import errors
import lxml.etree as ET
from typing import List


def get_text_elements(root: ET._Element) -> List[ET._Element]:
    return root.xpath("//p | //heading")

def replace_element_content(elem: ET._Element, new_xml_string: str) -> None:
    wrapped_str = f"<div>{new_xml_string}</div>"
    try:
        new_fragments = ET.fromstring(wrapped_str)

        for child in list(elem):
            elem.remove(child)

        elem.text = new_fragments.text
        for child in list(new_fragments):
            elem.append(child)

    except ET.XMLSyntaxError as e:
        print(f"Failed to parse LLM output for element. Error: {e}")
        print(f"LLM Output was: {new_xml_string}")
        print("Skipping this element...")

def process_task(analyser: callable, text: str, language: str) -> None:        
        for attempt in range(3):
            try:
                time.sleep(1 + (attempt * 2))
                return analyser(text, language)
            except errors.APIError as e:
                if e.code == 429:
                    print(f"Rate limited. Retrying element (attempt {attempt + 2})...")
                    raise e
                else:                    
                    print(f"API error: {e}. Retrying...")
            except Exception as e:
                print(f"Unexpected error: {e}. Retrying...")
        print("Max retries reached for this element. Skipping...")