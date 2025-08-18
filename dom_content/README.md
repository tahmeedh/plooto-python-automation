# DOM Content Analysis Files

This folder contains DOM analysis results from various pages in the Plooto application.

## 📁 File Structure

### Dashboard Page Analysis
- `dom_analysis_landing_page.json` - Analysis of the main dashboard page (Cars2U)
- `dom_analysis.json` - Original DOM analysis from the project setup

### Login Page Analysis
- `login_page_dom_analysis_YYYYMMDD_HHMMSS.json` - Timestamped analysis of login page elements

## 🔍 Analysis Types

### Clickable Elements
- Buttons, links, and interactive elements
- Element properties (text, class, ID, visibility, etc.)
- Intuit-specific element detection
- Position and size information

### Form Elements
- Input fields, selects, textareas
- Form validation attributes
- Placeholder text and labels

### Text Pattern Matching
- Elements containing specific keywords
- Login-related text patterns
- Intuit and QuickBooks references

### Page Metadata
- Page title and URL
- Total element counts
- Script and meta tag analysis

## 🎯 Key Findings

### Dashboard Page (dom_analysis_landing_page.json)
- **Status**: ✅ Successfully analyzed
- **Page**: Cars2U dashboard (already logged in)
- **Elements Found**: 1744 lines of DOM data
- **Key Elements**: Home, Settings, Cars2U navigation
- **Intuit Elements**: None found (expected - already authenticated)

### Login Page Analysis
- **Status**: ✅ Successfully analyzed
- **Purpose**: Find Intuit sign-in button and login elements
- **Patterns**: Searches for "intuit", "sign in", "login", "email", "password"
- **Output**: Timestamped JSON files with detailed element analysis

## 📊 Usage

### Running DOM Analysis
```bash
# Analyze dashboard page
python -m pytest DomAnalyzerLLM/dom_analyzer.py::test_analyze_dom -v --headed

# Analyze login page
python -m pytest DomAnalyzerLLM/login_page_dom_analyzer.py::test_analyze_login_page_dom -v --headed
```

### Viewing Results
```bash
# List all analysis files
ls -la dom_content/

# View specific analysis
cat dom_content/dom_analysis_landing_page.json | jq '.clickable_elements[0:5]'
```

## 🔧 File Format

Each JSON file contains:
```json
{
  "clickable_elements": [...],
  "form_elements": [...],
  "text_patterns": [...],
  "page_metadata": {...}
}
```

### Element Properties
- `tag`: HTML tag name
- `text`: Element text content
- `class`: CSS classes
- `id`: Element ID
- `visible`: Whether element is visible
- `clickable`: Whether element is clickable
- `testId`: Data-testid attribute
- `ariaLabel`: ARIA label
- `hasIntuitClass`: Contains Intuit-related classes
- `hasIntuitText`: Contains Intuit-related text

## 📈 Analysis History

- **2024-08-15**: Initial dashboard page analysis
- **2024-08-15**: Login page analysis implementation
- **2024-08-15**: Organized into dom_content folder

## 🎯 Next Steps

1. **Login Page Analysis**: Need to log out first to see actual login page
2. **Intuit Button Detection**: Find the "Sign in with Intuit" button
3. **Popup Analysis**: Analyze Intuit popup elements when button is clicked
4. **Form Validation**: Test login form validation and error handling

## 📝 Notes

- Files are automatically saved to this folder
- Timestamped files help track changes over time
- Analysis includes both visible and hidden elements
- Special focus on Intuit-related elements for testing
