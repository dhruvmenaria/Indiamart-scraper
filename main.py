from scraper import IndiamartScraper

if __name__ == "__main__":
    scraper = IndiamartScraper()
    print("Scraper initialized successfully")
    
    categories = scraper.get_categories()
    print(f"Found {len(categories)} categories")
    for cat in categories[:5]:
        print(cat)

    from exporter import DataExporter

    exporter = DataExporter()

    # Scrape 3 impcat categories
    impcat_categories = [c for c in categories if '/impcat/' in c['url']][:3]

    all_suppliers = []
    for cat in impcat_categories:
        print(f"\nScraping: {cat['name']}")
        suppliers = scraper.get_suppliers(cat['url'])
        for s in suppliers:
            s['category'] = cat['name']
        all_suppliers.extend(suppliers)
        print(f"Got {len(suppliers)} suppliers")

    print(f"\nTotal: {len(all_suppliers)} suppliers")
    exporter.to_csv(all_suppliers)
    exporter.to_json(all_suppliers)
    exporter.to_excel(all_suppliers)
