from playwright.sync_api import sync_playwright

def solve():
    urls = [f"https://sanand0.github.io/tdsdata/js_table/?seed={i}" for i in range(24, 34)]
    total_sum = 0
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        for url in urls:
            page.goto(url)
            page.wait_for_selector('table')
            
            tables = page.locator('table')
            for i in range(tables.count()):
                table = tables.nth(i)
                cells = table.locator('td, th')
                for j in range(cells.count()):
                    text = cells.nth(j).inner_text().strip()
                    if text:
                        try:
                            total_sum += float(text)
                        except ValueError:
                            pass
                            
        browser.close()
        
    print(f"Total sum is: {total_sum}")
    print(f"{int(total_sum)}")

if __name__ == "__main__":
    solve()
