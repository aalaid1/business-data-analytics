from http.server import ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

from server import Handler
server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
Thread(target=server.serve_forever, daemon=True).start()

with sync_playwright() as runtime:
    browser = runtime.chromium.launch(executable_path=__import__("os").getenv("CHROMIUM", "/usr/bin/chromium"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(f"http://127.0.0.1:{server.server_port}/")
    page.wait_for_selector('strong')
    for width in [360, 1280]:
        page.set_viewport_size({"width": width, "height": 800})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    query = page.locator
    assert query("strong").first.inner_text() == "238.50"
    query("#category").select_option("Writing")
    page.wait_for_function("document.querySelector('strong').textContent === '60.00'")
    query("#file").set_input_files(dict(name="bad.csv",mimeType="text/csv",buffer=b"bad"))
    page.wait_for_function("document.querySelector('#status').textContent.includes('Check')")
    assert query("progress").count() == 3
    query("#file").set_input_files(dict(name="bad.csv", mimeType="text/csv",
        buffer=b"product,quantity,price,unit_cost\n\xff,1,1,1"))
    page.wait_for_function("document.querySelector('#status').textContent.includes('UTF-8')")
    assert query("strong").first.inner_text() == "60.00"
    query("#file").set_input_files("sample.csv")
    page.wait_for_function("document.querySelector('strong').textContent === '162.00'")
    assert not errors, errors
    browser.close()
    print('Browser scenario passed')
