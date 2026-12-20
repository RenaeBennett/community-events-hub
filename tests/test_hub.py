import sys, pathlib
from playwright.sync_api import sync_playwright
page_url = pathlib.Path(sys.argv[1]).resolve().as_uri()
results, errors = [], []
def check(name, cond):
    results.append((name, bool(cond)))
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1280,"height":900}, accept_downloads=True)
    pg.on("console", lambda m: errors.append(m.text) if m.type=="error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(page_url)
    t = lambda sel: pg.locator(sel).inner_text().strip()
    check("initial completed = 7", t("#kCompleted")=="7")
    check("initial upcoming = 2", t("#kUpcoming")=="2")
    check("initial spent = $370", t("#kSpent")=="$370")
    check("initial funds left = $380", t("#kFunds")=="$380")
    check("initial overdue = 1", t("#kOverdue")=="1")
    check("goal message", "7 of your 10" in t("#goalMsg"))
    # reminder escalation
    pg.click("button[data-act=remind]")
    check("reminder 3 escalates to coordinator", "coordinator notified" in t("#actionList"))
    check("no more reminder button after 3", pg.locator("button[data-act=remind]").count()==0)
    # log contacts
    pg.click("button[data-act=log]")
    check("overdue clears after logging", t("#kOverdue")=="0" and "caught up" in t("#actionList"))
    # suggestions
    pg.click("button[data-act=add] >> nth=0")
    check("add suggestion -> upcoming 3", t("#kUpcoming")=="3")
    check("added event appears in table", "Neighborhood Wellness Fair" in t("#eventRows"))
    pg.click("button[data-act=dismiss] >> nth=0")
    check("dismiss removes a suggestion", pg.locator(".sugg").count()==1)
    # partners
    pg.click("button[data-act=partner] >> nth=0")
    check("partner follow-up marked done", pg.locator("button[data-act=partner]").count()==2)
    # new event: validation then success over limit
    pg.click("#newEventBtn"); pg.click("#saveBtn")
    check("form blocks empty name", "Enter an event name" in t("#fError"))
    pg.fill("#fName","Test Health Talk"); pg.fill("#fDate","2027-01-29"); pg.fill("#fCost","300"); pg.click("#saveBtn")
    check("new event saved", "Test Health Talk" in t("#eventRows"))
    check("over-limit flagged in budget", "Over limit" in t("#lLeft"))
    # export
    with pg.expect_download() as d: pg.click("#exportBtn")
    csv = pathlib.Path(d.value.path()).read_text()
    check("CSV export has header and new event", csv.startswith("Date,Event") and "Test Health Talk" in csv)
    # reset
    pg.click("#resetBtn")
    check("reset restores seed", t("#kUpcoming")=="2" and t("#kOverdue")=="1")
    # nav anchors exist
    check("nav targets exist", all(pg.locator(h).count()==1 for h in ["#events","#suggested","#partners","#budget"]))
    pg.screenshot(path="docs/screenshot-desktop.png", full_page=True)
    m = b.new_page(viewport={"width":390,"height":844}); m.goto(page_url)
    sw = m.evaluate("document.documentElement.scrollWidth")
    check("no horizontal page scroll at phone width", sw <= 391)
    m.screenshot(path="docs/screenshot-mobile.png", full_page=True)
    b.close()
for n, ok in results: print(("PASS " if ok else "FAIL ") + n)
print("console errors:", errors or "none")
print(f"{sum(o for _,o in results)}/{len(results)} passed")
