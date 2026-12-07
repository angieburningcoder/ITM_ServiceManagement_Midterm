from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":460,"height":2280},device_scale_factor=2)
    pg.goto("file:///home/claude/ch/scenes.html"); pg.wait_for_timeout(400)
    for i in range(1,7):
        pg.locator(f"#s{i}").screenshot(path=f"/home/claude/ch/scene{i}.png",omit_background=True)
    b.close()
