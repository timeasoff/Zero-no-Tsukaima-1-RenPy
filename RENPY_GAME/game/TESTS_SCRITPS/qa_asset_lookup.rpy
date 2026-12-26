init python:
    def qa_asset_lookup():
        import os, csv
        folder = os.environ.get("ZNT_SHOTS")
        if not folder:
            return
        report = os.path.join(config.basedir, "..", "WORKFLOW", "reports", "qa", "agent_technical_debt", "placeholders.csv")
        with open(report, encoding="utf-8-sig") as src:
            paths = sorted(set(r["matched_text"] for r in csv.DictReader(src) if r["category"] == "image_file_unresolved"))
        with open(os.path.join(folder, "asset_lookup.csv"), "w", newline="", encoding="utf-8-sig") as dst:
            writer = csv.writer(dst)
            writer.writerow(["path", "loadable"])
            for p in paths:
                writer.writerow([p, renpy.loadable(p)])

testsuite qa_asset_lookup:
    testcase resources:
        $ qa_asset_lookup()
