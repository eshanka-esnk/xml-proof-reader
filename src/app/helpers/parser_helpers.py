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