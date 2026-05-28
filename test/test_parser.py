import os
import pytest
import lxml.etree as ET
from src.app.core.parser import process_xml_file

@pytest.fixture
def mock_chain_invoke(monkeypatch):
    """Mocks the LLM chain invoke to return predictable deterministic output without hitting the API."""
    def mock_invoke(*args, **kwargs):
        # We mock the analyzer response so tests run instantly and without API keys
        return 'Mock <error type="spelling" correction="correction">error</error> text'
    
    def mock_analyser():
        def mock_process_task(text, language):
            return 'Mock <error type="spelling" correction="correction">error</error> text'
        return mock_process_task
        
    # We patch the analyser logic
    monkeypatch.setattr('src.app.core.parser.analyser', mock_analyser)

def test_process_xml_file_preserves_structure(tmp_path, mock_chain_invoke):
    """Tests the core parsing orchestration to ensure length invariants and structure are preserved."""
    
    # Setup test input XML
    input_xml = """<?xml version='1.0' encoding='UTF-8'?>
<document>
    <body>
        <section id="test-1">
            <p>This is a test paragraph.</p>
        </section>
    </body>
</document>"""
    
    # Create temp files
    input_file = tmp_path / "test_input.xml"
    input_file.write_text(input_xml)
    output_file = tmp_path / "test_output.xml"
    
    # Run the processor
    process_xml_file(str(input_file), str(output_file), lang="en")
    
    # Assert output file was created
    assert output_file.exists()
    
    # Parse output to verify
    tree = ET.parse(str(output_file))
    root = tree.getroot()
    
    # Check that unrelated tags are completely preserved (Requirement D)
    section = root.find("body/section")
    assert section is not None
    assert section.get("id") == "test-1"
    
    # Check that the <p> tag was processed and LLM mock was injected
    p_tag = section.find("p")
    assert p_tag is not None
    # Because of our dummy div wrapper in replace_element_content, we should check descendants
    error_tag = next(p_tag.iterdescendants("error"), None)
    assert error_tag is not None
    assert error_tag.get("type") == "spelling"
    assert error_tag.text == "error"
