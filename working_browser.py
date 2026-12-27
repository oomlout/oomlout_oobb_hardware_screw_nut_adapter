"""Check archive filters and exact offline downloads in headless Edge."""
from playwright.sync_api import sync_playwright
from catalogue import ROOT


def main(**kwargs):
    assembly, = (ROOT/"parts").glob("*_kit_*/assembly")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="msedge",headless=True)
        page = browser.new_page(offline=True,viewport={"width":1160,"height":850},has_touch=True)
        errors = []
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto((ROOT/"output/archive/finder.html").as_uri())
        assert "5032" in page.locator("output").inner_text()
        page.locator("#next").click()
        assert page.locator("output").inner_text().startswith("41")
        page.locator("select[name=status]").select_option("No solid")
        assert page.locator("tbody strong").count()==8 and page.locator("tbody a").count()==8
        page.locator("#clear").click()
        page.locator("select[name=family]").select_option("M2.5 nut")
        page.locator("select[name=diameter]").select_option("12")
        page.locator("select[name=depth]").select_option("2.1")
        assert page.locator("tbody tr").count()==4
        assert page.locator("tbody a").count()==8
        page.goto((assembly/"assembly_instructions.html").as_uri())
        assert page.locator("#jump").input_value()=="page-01"
        assert page.locator(".print-page").count()==8
        for label,name in (("Save PDF","assembly_instructions.pdf"),("Parts CSV","parts.csv")):
            with page.expect_download() as pending:
                page.get_by_role("button",name=label).click()
            assert pending.value.path().read_bytes()==(assembly/name).read_bytes()
        page.locator("#jump").select_option("page-03")
        assert page.locator("#links a").count()==7
        page.goto((assembly/"assembly_instructions.html").as_uri()+"#step-3")
        page.wait_for_function("document.querySelector('#jump').value==='page-04'")
        page.locator("#page").evaluate("img=>img.decode()")
        page.set_viewport_size({"width":390,"height":844})
        page.locator("#zoom").click()
        assert page.locator("#viewer").evaluate("v=>v.scrollWidth>v.clientWidth")
        page.locator("#zoom").click()
        page.keyboard.press("ArrowRight")
        assert page.locator("#jump").input_value()=="page-05"
        page.emulate_media(media="print")
        assert page.locator(".print-page").first.is_visible() and not page.locator("nav").is_visible()
        assert not errors,errors
        browser.close()
    print("Archive filters, PDF, CSV, seven links, mobile zoom, navigation and print mode passed.")


if __name__=="__main__":
    main()
