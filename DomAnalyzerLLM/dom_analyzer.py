import pytest
from playwright.sync_api import sync_playwright, Page
import json
from locators.auth.login import LoginPage

def analyze_dom_elements(page: Page):
    """Analyze DOM content to find clickable elements, hover states, and click functions"""
    
    # Get all clickable elements
    clickable_elements = page.eval_on_selector("body", """
        () => {
            const elements = [];
            const selectors = [
                'button', 'a', '[role="button"]', '[tabindex]', 
                'input[type="button"]', 'input[type="submit"]',
                '[onclick]', '[data-testid]', '[class*="click"]'
            ];
            
            selectors.forEach(selector => {
                document.querySelectorAll(selector).forEach(el => {
                    elements.push({
                        tag: el.tagName,
                        text: el.textContent?.trim() || '',
                        id: el.id || '',
                        class: el.className || '',
                        role: el.getAttribute('role') || '',
                        type: el.getAttribute('type') || '',
                        disabled: el.disabled || false,
                        visible: el.offsetParent !== null,
                        clickable: el.offsetParent !== null && !el.disabled,
                        testId: el.getAttribute('data-testid') || '',
                        ariaLabel: el.getAttribute('aria-label') || '',
                        title: el.getAttribute('title') || ''
                    });
                });
            });
            return elements;
        }
    """)
    
    # Get all elements with hover states
    hover_elements = page.eval_on_selector("body", """
        () => {
            const elements = [];
            const styleSheets = Array.from(document.styleSheets);
            const hoverSelectors = new Set();
            
            styleSheets.forEach(sheet => {
                try {
                    const rules = Array.from(sheet.cssRules || []);
                    rules.forEach(rule => {
                        if (rule.selectorText && rule.selectorText.includes(':hover')) {
                            hoverSelectors.add(rule.selectorText.replace(':hover', ''));
                        }
                    });
                } catch (e) {
                    // Cross-origin stylesheets will throw errors
                }
            });
            
            hoverSelectors.forEach(selector => {
                try {
                    document.querySelectorAll(selector).forEach(el => {
                        elements.push({
                            selector: selector,
                            tag: el.tagName,
                            text: el.textContent?.trim() || '',
                            class: el.className || '',
                            id: el.id || ''
                        });
                    });
                } catch (e) {
                    // Invalid selectors will throw errors
                }
            });
            return elements;
        }
    """)
    
    # Get all elements with click event listeners
    click_events = page.eval_on_selector("body", """
        () => {
            const elements = [];
            const allElements = document.querySelectorAll('*');
            
            allElements.forEach(el => {
                const hasClickHandler = el.onclick || 
                    el.getAttribute('onclick') || 
                    el.getAttribute('data-click') ||
                    el.getAttribute('ng-click') ||
                    el.getAttribute('v-on:click');
                
                if (hasClickHandler) {
                    elements.push({
                        tag: el.tagName,
                        text: el.textContent?.trim() || '',
                        id: el.id || '',
                        class: el.className || '',
                        clickHandler: hasClickHandler
                    });
                }
            });
            return elements;
        }
    """)
    
    return {
        'clickable_elements': clickable_elements,
        'hover_elements': hover_elements,
        'click_events': click_events
    }

def test_analyze_dom(page: Page):
    """Test to analyze DOM content"""
    url = "https://app.plooto.com"
    page.goto(url)
    login_page = LoginPage(page)
    login_page.login("tahmeedhossain@gmail.com", "Test1234!")
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(5000)  # Wait longer for page to fully load
    
    # Debug: Check what's on the page
    print(f"Current page title: {page.title()}")
    print(f"Current URL: {page.url}")
    
    # Wait a bit more and try to find the company section
    page.wait_for_timeout(3000)
    
    
    # Analyze DOM
    dom_analysis = analyze_dom_elements(page)
    
    # Print results
    print("\n=== CLICKABLE ELEMENTS ===")
    for elem in dom_analysis['clickable_elements'][:10]:  # Show first 10
        print(f"Tag: {elem['tag']}, Text: {elem['text']}, Class: {elem['class']}, Clickable: {elem['clickable']}")
    
    print("\n=== HOVER ELEMENTS ===")
    for elem in dom_analysis['hover_elements'][:10]:  # Show first 10
        print(f"Selector: {elem['selector']}, Tag: {elem['tag']}, Text: {elem['text']}")
    
    print("\n=== CLICK EVENTS ===")
    for elem in dom_analysis['click_events'][:10]:  # Show first 10
        print(f"Tag: {elem['tag']}, Text: {elem['text']}, Handler: {elem['clickHandler']}")
    
    # Save detailed results to file
    import os
    os.makedirs('dom_content', exist_ok=True)
    with open('dom_content/dom_analysis_landing_page.json', 'w') as f:
        json.dump(dom_analysis, f, indent=2)
    
    print(f"\nDetailed analysis saved to dom_content/dom_analysis_landing_page.json")
    print(f"Found {len(dom_analysis['clickable_elements'])} clickable elements")
    print(f"Found {len(dom_analysis['hover_elements'])} hover elements")
    print(f"Found {len(dom_analysis['click_events'])} click events")

