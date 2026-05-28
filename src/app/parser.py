import lxml.etree as ET
from src.app.chain import analyze_text

def process_xml_file(input_path: str, output_path: str):
    """
    Parses the input XML file, processes text elements using the LLM chain,
    and writes the annotated XML to the output path.
    """
    print(f"Parsing input file: {input_path}")
    tree = ET.parse(input_path)
    root = tree.getroot()
    
    # Process text inside <p> and <heading> tags
    elements_to_process = root.xpath('//p | //heading')
    print(f"Found {len(elements_to_process)} elements to process.")
    
    for i, elem in enumerate(elements_to_process):
        # We extract inner text. If it has children already, we might need a more complex extraction.
        # For this assignment, we assume leaf nodes with text.
        original_text = elem.text
        if original_text and original_text.strip():
            print(f"Processing element {i+1}/{len(elements_to_process)}...")
            # Analyze the text using LLM
            annotated_text_str = analyze_text(original_text.strip())
            
            # Since Gemini returns text with embedded <error> tags, we need to 
            # replace the element's content. We wrap it in a dummy tag to parse as XML.
            # Convert ampersands just in case, but rely on LLM to output valid XML.
            wrapped_str = f"<div>{annotated_text_str}</div>"
            try:
                new_fragments = ET.fromstring(wrapped_str)
                
                # Clear the element's existing content and children
                for child in list(elem):
                    elem.remove(child)
                
                # Replace with the new parsed content
                elem.text = new_fragments.text
                for child in list(new_fragments):
                    elem.append(child)
                    
            except ET.XMLSyntaxError as e:
                print(f"Failed to parse LLM output for element. Error: {e}")
                print(f"LLM Output was: {annotated_text_str}")
                print("Skipping this element...")
                
    print(f"Saving output to: {output_path}")
    tree.write(output_path, encoding="UTF-8", xml_declaration=True, pretty_print=True)
    print("Done!")
