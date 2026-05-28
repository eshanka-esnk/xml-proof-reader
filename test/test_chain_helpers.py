import os
import pytest
from src.app.helpers.chain_helpers import clean_llm_output

def test_clean_llm_output_removes_markdown():
    """Test that clean_llm_output correctly strips Markdown code blocks."""
    # Test 1: Standard markdown block
    input_str = "```xml\n<error>test</error>\n```"
    expected = "<error>test</error>"
    assert clean_llm_output(input_str) == expected

    # Test 2: Markdown block without language specifier
    input_str2 = "```\n<error>test</error>\n```"
    assert clean_llm_output(input_str2) == expected

    # Test 3: Raw string with no markdown (should remain unchanged)
    input_str3 = "<error>test</error>"
    assert clean_llm_output(input_str3) == expected

    # Test 4: String with whitespace padding
    input_str4 = "   ```xml\n<error>test</error>\n```   "
    assert clean_llm_output(input_str4.strip()) == expected
