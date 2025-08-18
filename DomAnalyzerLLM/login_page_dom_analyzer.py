import pytest
from playwright.sync_api import sync_playwright, Page
import json
from datetime import datetime

def analyze_login_page_dom(page: Page):
    """Analyze DOM content specifically for the login page to find Intuit and other login elements"""
    
    # Get all clickable elements with detailed analysis
    clickable_elements = page.eval_on_selector("body", """
        () => {
            const elements = [];
            const selectors = [
                'button', 'a', '[role="button"]', '[tabindex]', 
                'input[type="button"]', 'input[type="submit"]',
                '[onclick]', '[data-testid]', '[class*="click"]',
                '[class*="button"]', '[class*="btn"]'
            ];
            
            selectors.forEach(selector => {
                document.querySelectorAll(selector).forEach(el => {
                    const rect = el.getBoundingClientRect();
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
                        title: el.getAttribute('title') || '',
                        href: el.getAttribute('href') || '',
                        width: rect.width,
                        height: rect.height,
                        x: rect.x,
                        y: rect.y,
                        // Check for Intuit-specific attributes
                        hasIntuitClass: el.className.includes('intuit') || el.className.includes('Intuit'),
                        hasIntuitText: el.textContent?.toLowerCase().includes('intuit'),
                        hasIntuitAria: el.getAttribute('aria-label')?.toLowerCase().includes('intuit')
                    });
                });
            });
            return elements;
        }
    """)
    
    # Get all form elements
    form_elements = page.eval_on_selector("body", """
        () => {
            const elements = [];
            const selectors = ['input', 'select', 'textarea', 'form'];
            
            selectors.forEach(selector => {
                document.querySelectorAll(selector).forEach(el => {
                    elements.push({
                        tag: el.tagName,
                        type: el.getAttribute('type') || '',
                        id: el.id || '',
                        name: el.getAttribute('name') || '',
                        class: el.className || '',
                        placeholder: el.getAttribute('placeholder') || '',
                        value: el.value || '',
                        required: el.required || false,
                        disabled: el.disabled || false,
                        visible: el.offsetParent !== null,
                        testId: el.getAttribute('data-testid') || '',
                        ariaLabel: el.getAttribute('aria-label') || ''
                    });
                });
            });
            return elements;
        }
    """)
    
    # Get all elements with specific text patterns
    text_patterns = page.eval_on_selector("body", """
        () => {
            const elements = [];
            const patterns = ['intuit', 'sign in', 'login', 'email', 'password', 'quickbooks'];
            
            document.querySelectorAll('*').forEach(el => {
                const text = el.textContent?.toLowerCase() || '';
                const ariaLabel = el.getAttribute('aria-label')?.toLowerCase() || '';
                const title = el.getAttribute('title')?.toLowerCase() || '';
                
                patterns.forEach(pattern => {
                    if (text.includes(pattern) || ariaLabel.includes(pattern) || title.includes(pattern)) {
                        elements.push({
                            tag: el.tagName,
                            text: el.textContent?.trim() || '',
                            ariaLabel: el.getAttribute('aria-label') || '',
                            title: el.getAttribute('title') || '',
                            class: el.className || '',
                            id: el.id || '',
                            pattern: pattern,
                            visible: el.offsetParent !== null
                        });
                    }
                });
            });
            return elements;
        }
    """)
    
    # Get page metadata
    page_metadata = page.eval_on_selector("body", """
        () => {
            return {
                title: document.title,
                url: window.location.href,
                hasIntuitScript: Array.from(document.scripts).some(script => 
                    script.src && script.src.includes('intuit')
                ),
                hasIntuitMeta: Array.from(document.querySelectorAll('meta')).some(meta => 
                    meta.content && meta.content.toLowerCase().includes('intuit')
                ),
                totalElements: document.querySelectorAll('*').length,
                totalButtons: document.querySelectorAll('button').length,
                totalInputs: document.querySelectorAll('input').length,
                totalLinks: document.querySelectorAll('a').length
            };
        }
    """)
    
    return {
        'clickable_elements': clickable_elements,
        'form_elements': form_elements,
        'text_patterns': text_patterns,
        'page_metadata': page_metadata
    }

def test_analyze_login_page_dom(page: Page):
    """Test to analyze DOM content specifically for the login page"""
    url = "https://app.plooto.com"
    page.goto(url)
    
    # Wait for page to load
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(3000)
    
    # Debug: Check what's on the page
    print(f"Current page title: {page.title()}")
    print(f"Current URL: {page.url}")
    
    # Analyze DOM
    dom_analysis = analyze_login_page_dom(page)
    
    # Print summary
    print(f"\n📊 Page Analysis Summary:")
    print(f"Title: {dom_analysis['page_metadata']['title']}")
    print(f"URL: {dom_analysis['page_metadata']['url']}")
    print(f"Total elements: {dom_analysis['page_metadata']['totalElements']}")
    print(f"Total buttons: {dom_analysis['page_metadata']['totalButtons']}")
    print(f"Total inputs: {dom_analysis['page_metadata']['totalInputs']}")
    print(f"Total links: {dom_analysis['page_metadata']['totalLinks']}")
    print(f"Has Intuit scripts: {dom_analysis['page_metadata']['hasIntuitScript']}")
    print(f"Has Intuit meta: {dom_analysis['page_metadata']['hasIntuitMeta']}")
    
    # Print clickable elements
    print(f"\n🎯 Clickable Elements ({len(dom_analysis['clickable_elements'])} found):")
    for i, elem in enumerate(dom_analysis['clickable_elements'][:15]):  # Show first 15
        print(f"{i+1}. {elem['tag']}: '{elem['text']}' (Class: {elem['class'][:50]}...)")
        if elem['hasIntuitClass'] or elem['hasIntuitText'] or elem['hasIntuitAria']:
            print(f"   ⭐ INTUIT-RELATED: {elem['text']}")
    
    # Print form elements
    print(f"\n📝 Form Elements ({len(dom_analysis['form_elements'])} found):")
    for i, elem in enumerate(dom_analysis['form_elements'][:10]):  # Show first 10
        print(f"{i+1}. {elem['tag']} ({elem['type']}): '{elem['placeholder']}' (Name: {elem['name']})")
    
    # Print text patterns
    print(f"\n🔍 Text Pattern Matches ({len(dom_analysis['text_patterns'])} found):")
    for i, elem in enumerate(dom_analysis['text_patterns'][:10]):  # Show first 10
        print(f"{i+1}. {elem['tag']}: '{elem['text']}' (Pattern: {elem['pattern']})")
    
    # Save detailed results to file
    import os
    os.makedirs('dom_content', exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f'dom_content/login_page_dom_analysis_{timestamp}.json'
    
    with open(filename, 'w') as f:
        json.dump(dom_analysis, f, indent=2)
    
    print(f"\n💾 Detailed analysis saved to {filename}")
    
    # Check if we found any Intuit-related elements
    intuit_elements = [elem for elem in dom_analysis['clickable_elements'] 
                      if elem['hasIntuitClass'] or elem['hasIntuitText'] or elem['hasIntuitAria']]
    
    if intuit_elements:
        print(f"\n✅ Found {len(intuit_elements)} Intuit-related elements:")
        for elem in intuit_elements:
            print(f"   - {elem['tag']}: '{elem['text']}' (Class: {elem['class']})")
    else:
        print(f"\n❌ No Intuit-related elements found on this page")
        print(f"   This might mean we're already logged in or on a different page")
    
    # Check if we're on the login page
    if "login" in page.url.lower() or "signin" in page.url.lower():
        print(f"\n✅ Currently on login page")
    else:
        print(f"\n⚠️  Not on login page - current URL: {page.url}")
        print(f"   You may need to log out first to see the login page")
