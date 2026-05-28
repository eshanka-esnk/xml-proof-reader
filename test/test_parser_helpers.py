import pytest
import lxml.etree as ET
from src.app.helpers.parser_helpers import get_text_elements, replace_element_content

def test_get_text_elements():
    """Test that get_text_elements correctly identifies <p> and <heading> tags."""
    xml_data = '''<?xml version="1.0"?>
    <document>
        <body>
            <heading level="1">Title</heading>
            <p>Paragraph 1</p>
            <div>
                <p>Nested Paragraph 2</p>
            </div>
            <span>Ignored text</span>
        </body>
    </document>
    '''
    root = ET.fromstring(xml_data)
    elements = get_text_elements(root)
    
    # Should find 1 heading and 2 paragraphs
    assert len(elements) == 3
    tags = [elem.tag for elem in elements]
    assert tags.count("p") == 2
    assert tags.count("heading") == 1

def test_replace_element_content():
    """Test that an element's inner content is correctly replaced with XML nodes."""
    # Setup original element
    original_xml = '<p>The firm reported $2,000,000.</p>'
    elem = ET.fromstring(original_xml)
    
    # Setup LLM mock output (annotated text)
    new_content = 'The firm reported <error type="styleguide" correction="$2 million">$2,000,000</error>.'
    
    # Replace content
    replace_element_content(elem, new_content)
    
    # Verify the structure has changed correctly
    result_str = ET.tostring(elem, encoding="unicode")
    
    # The parent <p> tag should remain untouched
    assert result_str.startswith("<p>")
    assert result_str.endswith("</p>")
    
    # The inner content should now contain the error tag
    assert "<error" in result_str
    assert 'correction="$2 million"' in result_str
    
    # Check that it parsed as real XML children, not escaped text
    children = list(elem)
    assert len(children) == 1
    assert children[0].tag == "error"
    assert children[0].text == "$2,000,000"
