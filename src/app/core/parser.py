import lxml.etree as ET
from src.app.core.chain import analyze_text
from src.app.helpers.parser_helpers import get_text_elements, replace_element_content


def process_xml_file(input_path: str, output_path: str, lang: str = "en") -> None:
    print(f"Parsing input file: {input_path}")
    tree = ET.parse(input_path)
    root = tree.getroot()
    elements_to_process = get_text_elements(root)
    print(f"Found {len(elements_to_process)} elements to process.")
    for i, elem in enumerate(elements_to_process):
        original_text = elem.text
        if original_text and original_text.strip():
            print(f"Processing element {i + 1}/{len(elements_to_process)}...")
            annotated_text_str = analyze_text(original_text.strip(), lang)
            replace_element_content(elem, annotated_text_str)
    print(f"Saving output to: {output_path}")
    tree.write(output_path, encoding="UTF-8", xml_declaration=True, pretty_print=False)
    print("Done!")