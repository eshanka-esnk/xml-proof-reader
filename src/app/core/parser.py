import lxml.etree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from src.app.core.analyse import analyser
from src.app.helpers.parser_helpers import get_text_elements, replace_element_content, process_task


def process_xml_file(input_path: str, output_path: str, lang: str = "en") -> None:
    print(f"Parsing input file: {input_path}")
    tree = ET.parse(input_path)
    root = tree.getroot()
    elements_to_process = get_text_elements(root)
    analyze_text = analyser()
    tasks = [(elem, elem.text.strip()) for elem in elements_to_process if elem.text and elem.text.strip()]
    print(f"Initiating parallel processing for {len(tasks)} processes...")
    
    with ThreadPoolExecutor(max_workers=3) as executor:
        future_to_elem = {
            executor.submit(process_task, analyze_text, text, lang): elem 
            for elem, text in tasks
        }
        completed = 0
        for future in as_completed(future_to_elem):
            proc = future_to_elem[future]
            completed += 1
            print(f"Completed process {completed}/{len(tasks)}...")
            try:
                annotated_text_str = future.result()
                replace_element_content(proc, annotated_text_str)
            except Exception as exc:
                print(f"process generated an exception: {exc}")
    print(f"Saving output to: {output_path}")
    tree.write(output_path, encoding="UTF-8", xml_declaration=True, pretty_print=False)
    print("Done!")