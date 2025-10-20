# 🧪 Testing Guide for Python Code Generator

This guide provides comprehensive testing procedures for the Together AI Streamlit Code Generator application.

## Table of Contents

1. [Automated Testing](#automated-testing)
2. [Manual Testing](#manual-testing)
3. [Test Cases](#test-cases)
4. [Performance Testing](#performance-testing)
5. [Deployment Testing](#deployment-testing)

## Automated Testing

### Setup Testing Environment

```bash
# Install testing dependencies
pip install pytest pytest-mock pytest-cov

# Run all tests
pytest test_app.py -v

# Run with coverage report
pytest test_app.py -v --cov=app --cov-report=html

# Run specific test class
pytest test_app.py::TestCodeGeneration -v

# Run specific test
pytest test_app.py::TestCodeGeneration::test_generate_code_success -v
```

### Test Coverage

The test suite covers:

- ✅ Together AI client initialization
- ✅ API key validation
- ✅ Code generation with default parameters
- ✅ Code generation with custom parameters
- ✅ Error handling and edge cases
- ✅ Different model configurations
- ✅ Parameter validation (temperature, max_tokens)
- ✅ Example prompts functionality
- ✅ Integration workflows

### Expected Test Results

All tests should pass:

```
test_app.py::TestTogetherClient::test_get_together_client_success PASSED
test_app.py::TestTogetherClient::test_get_together_client_no_api_key PASSED
test_app.py::TestCodeGeneration::test_generate_code_success PASSED
test_app.py::TestCodeGeneration::test_generate_code_with_custom_parameters PASSED
test_app.py::TestCodeGeneration::test_generate_code_error_handling PASSED
...
======================== XX passed in X.XXs ========================
```

## Manual Testing

### Pre-Deployment Testing (Local)

#### Test 1: Application Startup

**Steps:**
1. Set environment variable: `export TOGETHER_API_KEY="your_key"`
2. Run: `streamlit run app.py`
3. Open browser to `http://localhost:8501`

**Expected Result:**
- ✅ App loads without errors
- ✅ UI displays correctly
- ✅ No error messages in console
- ✅ Sidebar shows configuration options

**Status:** [ ] Pass [ ] Fail

---

#### Test 2: Basic Code Generation

**Steps:**
1. Enter prompt: "Write a function to reverse a string"
2. Click "Generate Code" button
3. Wait for response

**Expected Result:**
- ✅ Loading spinner appears
- ✅ Success message displayed
- ✅ Code appears in right panel
- ✅ Code is syntactically valid Python
- ✅ Download button appears

**Status:** [ ] Pass [ ] Fail

**Generated Code Quality:**
- [ ] Has function definition
- [ ] Includes docstring
- [ ] Has proper indentation
- [ ] Includes comments
- [ ] Solves the requested task

---

#### Test 3: Example Prompts

**Steps:**
1. Click any example prompt in sidebar
2. Verify prompt appears in text area
3. Click "Generate Code"

**Expected Result:**
- ✅ Prompt auto-fills correctly
- ✅ Code generates successfully
- ✅ Generated code matches prompt intent

**Test Each Example:**
- [ ] Reverse a string
- [ ] Binary search tree
- [ ] CSV statistics
- [ ] Timing decorator
- [ ] Email validation
- [ ] Flask REST API
- [ ] Longest palindrome
- [ ] Connection pool

**Status:** [ ] Pass [ ] Fail

---

#### Test 4: Model Selection

**Steps:**
1. Open sidebar "Select Model" dropdown
2. Try each model:
   - Llama 3.1 8B (Fast)
   - Llama 3.1 70B (Powerful)
   - CodeLlama 34B
   - Mixtral 8x7B
3. Generate code with each model

**Expected Result:**
- ✅ All models appear in dropdown
- ✅ Model selection persists
- ✅ Code generates with each model
- ✅ Different models may produce different results

**Status:** [ ] Pass [ ] Fail

---

#### Test 5: Advanced Settings

**Steps:**
1. Expand "Advanced Settings" in sidebar
2. Adjust "Max Tokens" slider (500-4000)
3. Adjust "Temperature" slider (0.0-1.0)
4. Generate code with different settings

**Expected Result:**
- ✅ Sliders work smoothly
- ✅ Values update correctly
- ✅ Settings affect generation
- ✅ Lower temperature = more deterministic
- ✅ Higher max_tokens = longer code

**Test Combinations:**
- [ ] Temperature 0.0, Max Tokens 500
- [ ] Temperature 0.5, Max Tokens 2000
- [ ] Temperature 1.0, Max Tokens 4000

**Status:** [ ] Pass [ ] Fail

---

#### Test 6: Code Download

**Steps:**
1. Generate any code
2. Click "Download Code" button
3. Check downloaded file

**Expected Result:**
- ✅ File downloads as `generated_code.py`
- ✅ File contains generated code
- ✅ File is valid Python
- ✅ File can be executed (if applicable)

**Status:** [ ] Pass [ ] Fail

---

#### Test 7: Session State

**Steps:**
1. Generate code for prompt A
2. Generate code for prompt B
3. Check if previous code is replaced

**Expected Result:**
- ✅ New code replaces old code
- ✅ "View Original Prompt" shows correct prompt
- ✅ No mixing of different generations

**Status:** [ ] Pass [ ] Fail

---

#### Test 8: Error Handling

**Steps:**
1. Test with invalid API key
2. Test with empty prompt
3. Test with very long prompt (1000+ words)
4. Test with special characters

**Expected Result:**
- ✅ Invalid API key shows error message
- ✅ Empty prompt shows appropriate message
- ✅ Long prompts handled gracefully
- ✅ Special characters don't break app

**Status:** [ ] Pass [ ] Fail

---

#### Test 9: UI Responsiveness

**Steps:**
1. Resize browser window
2. Test on different screen sizes
3. Check mobile view (if applicable)

**Expected Result:**
- ✅ Layout adapts to window size
- ✅ No horizontal scrolling
- ✅ Buttons remain accessible
- ✅ Text remains readable

**Status:** [ ] Pass [ ] Fail

---

#### Test 10: Performance

**Steps:**
1. Generate code 5 times in succession
2. Monitor response times
3. Check for memory leaks

**Expected Result:**
- ✅ Consistent response times
- ✅ No significant slowdown
- ✅ No browser crashes
- ✅ Memory usage stable

**Average Response Time:** _____ seconds

**Status:** [ ] Pass [ ] Fail

---

## Test Cases by Complexity

### Simple Tasks (Should complete in < 10 seconds)

| Prompt | Expected Elements | Pass/Fail |
|--------|------------------|-----------|
| "Write a function to add two numbers" | `def`, `+`, `return` | [ ] |
| "Create a hello world program" | `print`, `"Hello"` | [ ] |
| "Write a function to check if number is even" | `%`, `==`, `return` | [ ] |
| "Create a list of squares from 1 to 10" | `[`, `**2`, `range` | [ ] |

### Medium Tasks (Should complete in < 20 seconds)

| Prompt | Expected Elements | Pass/Fail |
|--------|------------------|-----------|
| "Write a class for a simple calculator" | `class`, `def __init__`, methods | [ ] |
| "Create a function to find prime numbers" | loop, modulo, logic | [ ] |
| "Write a binary search implementation" | recursion/loop, comparison | [ ] |
| "Create a dictionary from two lists" | `zip`, `dict` | [ ] |

### Complex Tasks (Should complete in < 30 seconds)

| Prompt | Expected Elements | Pass/Fail |
|--------|------------------|-----------|
| "Create a REST API with Flask for user management" | Flask, routes, CRUD | [ ] |
| "Write a web scraper using BeautifulSoup" | requests, BS4, parsing | [ ] |
| "Create a data analysis script with pandas" | pandas, analysis methods | [ ] |
| "Write a multi-threaded file processor" | threading, queue, locks | [ ] |

### Edge Cases

| Prompt | Expected Behavior | Pass/Fail |
|--------|------------------|-----------|
| Empty string "" | Graceful handling or error | [ ] |
| Very long prompt (500+ words) | Truncation or full processing | [ ] |
| Prompt with code snippets | Understands context | [ ] |
| Non-English prompt | Attempts generation | [ ] |
| Ambiguous prompt "write code" | Asks for clarification or generic | [ ] |

## Performance Testing

### Response Time Benchmarks

Test the same prompt 10 times and record:

```
Prompt: "Write a function to reverse a string"

Run 1: _____ seconds
Run 2: _____ seconds
Run 3: _____ seconds
Run 4: _____ seconds
Run 5: _____ seconds
Run 6: _____ seconds
Run 7: _____ seconds
Run 8: _____ seconds
Run 9: _____ seconds
Run 10: _____ seconds

Average: _____ seconds
Min: _____ seconds
Max: _____ seconds
```

**Acceptable Range:** 2-15 seconds (depending on model and complexity)

### Load Testing

1. Generate 20 different code samples in one session
2. Monitor:
   - Browser memory usage
   - Response time degradation
   - Any errors or crashes

**Results:**
- Starting memory: _____ MB
- Ending memory: _____ MB
- Memory increase: _____ MB
- Errors encountered: _____

## Deployment Testing (Streamlit Cloud)

### Post-Deployment Checklist

#### Test 1: Public URL Access

**Steps:**
1. Open deployment URL in incognito/private window
2. Verify app loads

**Expected Result:**
- ✅ URL is accessible
- ✅ App loads completely
- ✅ No 404 or 500 errors

**Status:** [ ] Pass [ ] Fail

---

#### Test 2: API Key Configuration

**Steps:**
1. Test code generation on deployed app
2. Verify API calls work

**Expected Result:**
- ✅ No API key errors
- ✅ Code generates successfully
- ✅ Secrets properly configured

**Status:** [ ] Pass [ ] Fail

---

#### Test 3: Cross-Browser Testing

Test on multiple browsers:

| Browser | Version | Status | Notes |
|---------|---------|--------|-------|
| Chrome | _____ | [ ] Pass [ ] Fail | |
| Firefox | _____ | [ ] Pass [ ] Fail | |
| Safari | _____ | [ ] Pass [ ] Fail | |
| Edge | _____ | [ ] Pass [ ] Fail | |

---

#### Test 4: Mobile Testing

Test on mobile devices:

| Device | OS | Status | Notes |
|--------|-----|--------|-------|
| iPhone | iOS _____ | [ ] Pass [ ] Fail | |
| Android | Android _____ | [ ] Pass [ ] Fail | |
| Tablet | _____ | [ ] Pass [ ] Fail | |

---

#### Test 5: Concurrent Users

**Steps:**
1. Open app in 3 different browsers simultaneously
2. Generate code in each
3. Verify no interference

**Expected Result:**
- ✅ Each session independent
- ✅ No shared state issues
- ✅ All generations successful

**Status:** [ ] Pass [ ] Fail

---

## Regression Testing

After any code changes, re-run:

1. ✅ All automated tests (`pytest test_app.py -v`)
2. ✅ Basic code generation (Test 2)
3. ✅ Model selection (Test 4)
4. ✅ Download functionality (Test 6)
5. ✅ Error handling (Test 8)

## Bug Report Template

If you find issues, document them:

```
**Bug Title:** 
**Severity:** [ ] Critical [ ] High [ ] Medium [ ] Low
**Environment:** [ ] Local [ ] Deployed
**Browser:** 
**Steps to Reproduce:**
1. 
2. 
3. 

**Expected Result:**

**Actual Result:**

**Screenshots:**

**Console Errors:**

**Additional Notes:**
```

## Testing Sign-Off

**Tester Name:** _____________________
**Date:** _____________________
**Overall Status:** [ ] All Tests Passed [ ] Issues Found

**Summary:**
- Total Tests Run: _____
- Passed: _____
- Failed: _____
- Blocked: _____

**Critical Issues:**
1. 
2. 

**Recommendations:**

**Approved for Submission:** [ ] Yes [ ] No

---

## Continuous Testing

For ongoing development:

1. **Before each commit:** Run automated tests
2. **Before deployment:** Run full manual test suite
3. **After deployment:** Run deployment checklist
4. **Weekly:** Performance benchmarks
5. **Monthly:** Full regression testing

## Resources

- [Streamlit Testing Documentation](https://docs.streamlit.io/library/advanced-features/testing)
- [Pytest Documentation](https://docs.pytest.org/)
- [Together AI API Status](https://status.together.ai/)

---

**Remember:** Quality testing ensures a better grade and a more reliable application! 🚀

