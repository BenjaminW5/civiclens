# Packaging changes / 整理改动

The original source directory was not modified. This repository is a separate portfolio copy.

## Preserved / 保留

- Original population, education and economy dashboard layouts and chart content.
- All non-empty inline JavaScript blocks in the three main dashboards are identical to the source snapshot.
- All 10 supplied CSV tables are byte-for-byte identical to the source snapshot.
- Original chart-export HTML files and referenced map resources.

## Small runtime fixes / 必要运行修复

- Removed unused database imports from the Flask entry point; retained the four original page routes and added `/index.html` compatibility.
- Fixed broken landing-page resource links and supplied a small SVG logo for missing image references.
- Removed duplicate ECharts script loading and guarded chart resizing when no instance exists.
- Removed unused TinyMCE initialization from the template helper script; the dashboards do not contain an editor.

## Presentation / 展示整理

- Added CivicLens branding, bilingual illustrated READMEs, and source attribution.
- Added a gradient fallback for missing landing-page background images.
- Kept a focused runtime package: excluded IDE caches, duplicate/unreferenced assets, the large archive and shapefiles, and the unrelated rental-analysis MySQL script. These remain in the original local source directory.
- No chart data, calculations, or inline chart configurations were rewritten. No database or new application framework was added.

## Verification / 验证

- Five route checks (including `/index.html`) and directly linked local assets return HTTP 200 using Flask's test client.
- Population, education and economy pages were visually checked in the browser.
- CSV byte comparison and inline chart-script comparisons passed against the supplied source.
