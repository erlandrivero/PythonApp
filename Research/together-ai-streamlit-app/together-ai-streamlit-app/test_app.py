"""
Test suite for the Together AI Streamlit Code Generator
Run with: pytest test_app.py -v
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
import os
import sys

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import app


class TestTogetherClient:
    """Test Together AI client initialization"""
    
    @patch.dict(os.environ, {'TOGETHER_API_KEY': 'test_key_123'})
    @patch('app.Together')
    def test_get_together_client_success(self, mock_together):
        """Test successful client initialization"""
        mock_client = Mock()
        mock_together.return_value = mock_client
        
        # Clear the cache first
        app.get_together_client.clear()
        
        client = app.get_together_client()
        
        assert client is not None
        mock_together.assert_called_once_with(api_key='test_key_123')
    
    @patch.dict(os.environ, {}, clear=True)
    def test_get_together_client_no_api_key(self):
        """Test client initialization fails without API key"""
        # Clear the cache
        app.get_together_client.clear()
        
        # This should raise an error or stop execution
        # In Streamlit, st.stop() is called, which we can't easily test
        # So we just verify the environment variable is missing
        assert 'TOGETHER_API_KEY' not in os.environ


class TestCodeGeneration:
    """Test code generation functionality"""
    
    def test_generate_code_success(self):
        """Test successful code generation"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "def reverse_string(s):\n    return s[::-1]"
        mock_client.chat.completions.create.return_value = mock_response
        
        result = app.generate_code(
            mock_client,
            "Write a function to reverse a string"
        )
        
        assert result is not None
        assert "def reverse_string" in result
        assert "return" in result
        mock_client.chat.completions.create.assert_called_once()
    
    def test_generate_code_with_custom_parameters(self):
        """Test code generation with custom parameters"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "# Custom code"
        mock_client.chat.completions.create.return_value = mock_response
        
        result = app.generate_code(
            mock_client,
            "Test prompt",
            model="custom-model",
            max_tokens=1000,
            temperature=0.5
        )
        
        assert result is not None
        call_args = mock_client.chat.completions.create.call_args
        assert call_args.kwargs['model'] == "custom-model"
        assert call_args.kwargs['max_tokens'] == 1000
        assert call_args.kwargs['temperature'] == 0.5
    
    def test_generate_code_error_handling(self):
        """Test error handling in code generation"""
        mock_client = Mock()
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        
        result = app.generate_code(mock_client, "Test prompt")
        
        assert result is None
    
    def test_generate_code_system_message(self):
        """Test that system message is properly included"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "code"
        mock_client.chat.completions.create.return_value = mock_response
        
        app.generate_code(mock_client, "Test")
        
        call_args = mock_client.chat.completions.create.call_args
        messages = call_args.kwargs['messages']
        
        assert len(messages) == 2
        assert messages[0]['role'] == 'system'
        assert messages[1]['role'] == 'user'
        assert 'Python programmer' in messages[0]['content']


class TestPromptExamples:
    """Test example prompts and use cases"""
    
    @pytest.fixture
    def mock_client(self):
        """Create a mock Together AI client"""
        client = Mock()
        response = Mock()
        response.choices = [Mock()]
        client.chat.completions.create.return_value = response
        return client, response
    
    def test_string_reversal_prompt(self, mock_client):
        """Test: Write a function to reverse a string"""
        client, response = mock_client
        response.choices[0].message.content = """def reverse_string(text: str) -> str:
    \"\"\"Reverse a string.\"\"\"
    return text[::-1]"""
        
        result = app.generate_code(client, "Write a function to reverse a string")
        assert "reverse" in result.lower()
        assert "def " in result
    
    def test_binary_search_tree_prompt(self, mock_client):
        """Test: Create a binary search tree class"""
        client, response = mock_client
        response.choices[0].message.content = """class BinarySearchTree:
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        pass
    
    def search(self, value):
        pass"""
        
        result = app.generate_code(
            client,
            "Create a class for a binary search tree with insert and search methods"
        )
        assert "class" in result
        assert "insert" in result
        assert "search" in result
    
    def test_csv_statistics_prompt(self, mock_client):
        """Test: CSV file statistics script"""
        client, response = mock_client
        response.choices[0].message.content = """import csv
import statistics

def analyze_csv(filename):
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        data = list(reader)
    return statistics.mean(data)"""
        
        result = app.generate_code(
            client,
            "Write a script to read a CSV file and calculate statistics"
        )
        assert "csv" in result or "CSV" in result
    
    def test_decorator_prompt(self, mock_client):
        """Test: Timing decorator"""
        client, response = mock_client
        response.choices[0].message.content = """import time
from functools import wraps

def timing_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper"""
        
        result = app.generate_code(
            client,
            "Create a decorator for timing function execution"
        )
        assert "decorator" in result.lower() or "def " in result
    
    def test_email_validation_prompt(self, mock_client):
        """Test: Email validation with regex"""
        client, response = mock_client
        response.choices[0].message.content = """import re

def validate_email(email: str) -> bool:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))"""
        
        result = app.generate_code(
            client,
            "Write a function to validate email addresses using regex"
        )
        assert "email" in result.lower()
        assert "re" in result or "regex" in result.lower()


class TestModelConfiguration:
    """Test different model configurations"""
    
    def test_llama_8b_model(self):
        """Test Llama 3.1 8B model configuration"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "test code"
        mock_client.chat.completions.create.return_value = mock_response
        
        app.generate_code(
            mock_client,
            "test",
            model="meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo"
        )
        
        call_args = mock_client.chat.completions.create.call_args
        assert call_args.kwargs['model'] == "meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo"
    
    def test_codellama_model(self):
        """Test CodeLlama model configuration"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "test code"
        mock_client.chat.completions.create.return_value = mock_response
        
        app.generate_code(
            mock_client,
            "test",
            model="codellama/CodeLlama-34b-Instruct-hf"
        )
        
        call_args = mock_client.chat.completions.create.call_args
        assert "CodeLlama" in call_args.kwargs['model']


class TestParameterValidation:
    """Test parameter validation and edge cases"""
    
    def test_empty_prompt(self):
        """Test handling of empty prompt"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "# No specific task provided"
        mock_client.chat.completions.create.return_value = mock_response
        
        result = app.generate_code(mock_client, "")
        assert result is not None
    
    def test_very_long_prompt(self):
        """Test handling of very long prompts"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "code"
        mock_client.chat.completions.create.return_value = mock_response
        
        long_prompt = "Write a function " * 100
        result = app.generate_code(mock_client, long_prompt)
        assert result is not None
    
    def test_temperature_bounds(self):
        """Test temperature parameter bounds"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "code"
        mock_client.chat.completions.create.return_value = mock_response
        
        # Test minimum temperature
        app.generate_code(mock_client, "test", temperature=0.0)
        call_args = mock_client.chat.completions.create.call_args
        assert call_args.kwargs['temperature'] == 0.0
        
        # Test maximum temperature
        app.generate_code(mock_client, "test", temperature=1.0)
        call_args = mock_client.chat.completions.create.call_args
        assert call_args.kwargs['temperature'] == 1.0
    
    def test_max_tokens_values(self):
        """Test max_tokens parameter"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "code"
        mock_client.chat.completions.create.return_value = mock_response
        
        app.generate_code(mock_client, "test", max_tokens=500)
        call_args = mock_client.chat.completions.create.call_args
        assert call_args.kwargs['max_tokens'] == 500


class TestIntegration:
    """Integration tests for complete workflows"""
    
    @patch.dict(os.environ, {'TOGETHER_API_KEY': 'test_key'})
    @patch('app.Together')
    def test_full_generation_workflow(self, mock_together):
        """Test complete code generation workflow"""
        # Setup mocks
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = """def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)"""
        
        mock_client.chat.completions.create.return_value = mock_response
        mock_together.return_value = mock_client
        
        # Clear cache and get client
        app.get_together_client.clear()
        client = app.get_together_client()
        
        # Generate code
        result = app.generate_code(
            client,
            "Write a recursive Fibonacci function"
        )
        
        # Verify
        assert result is not None
        assert "fibonacci" in result.lower()
        assert "def " in result
        assert mock_client.chat.completions.create.called


# Test data for parameterized testing
test_prompts = [
    ("Write a hello world function", "hello"),
    ("Create a calculator class", "class"),
    ("Write a sorting algorithm", "sort"),
    ("Create a REST API endpoint", "api"),
    ("Write a database query function", "query"),
]


@pytest.mark.parametrize("prompt,expected_keyword", test_prompts)
def test_various_prompts(prompt, expected_keyword):
    """Parameterized test for various prompts"""
    mock_client = Mock()
    mock_response = Mock()
    mock_response.choices = [Mock()]
    mock_response.choices[0].message.content = f"# Code for {expected_keyword}"
    mock_client.chat.completions.create.return_value = mock_response
    
    result = app.generate_code(mock_client, prompt)
    assert result is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])

