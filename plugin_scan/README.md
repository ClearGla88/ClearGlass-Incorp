# ClearGlass Plugin Scan

A live page that scans every plugin in the public Claude plugin directory and picks one real plugin per business role.

Published copy: https://claude.ai/artifact/XzEiZAgcBrZ3HDNDess9Br (private until shared from the page's Share menu).

## Files

| File | What it is |
|---|---|
| `index.html` | The page. It loads `plugins.json` from the same folder and d3 7.9.0 from cdnjs. |
| `plugins.json` | The data, built on 2026-11-19: 534 plugins. |
| `build_data.py` | Rebuilds `plugins.json` from the two sources below. Standard library only. |

## Sources

1. https://claude.com/plugins. The page embeds its full catalog: title, slug, description, install count, maker and verified flag. On 2026-11-19 it listed 534 plugins. 228 of them show no install count.
2. `anthropics/claude-plugins-official`, file `.claude-plugin/marketplace.json`. This adds the listed category and author for the 293 plugins whose slug matches. Categories for the rest are inferred from the description, and the page marks those as inferred.

## Pick rule

A plugin is a candidate for a role when one of the role's terms appears in its title, slug or maker. The candidate with the most installs wins. Terms and presets are in `ROLE_PRESETS` in `build_data.py`.

Picks on 2026-11-19, small-business preset: Stripe, shopify-ai-toolkit, legalzoom, Zapier, Figma, Vibe Prospecting, Intuit QuickBooks.

## Refresh the data

```bash
cd plugin_scan
python3 build_data.py        # fetches both sources and rewrites plugins.json
python3 -m http.server 8000  # then open http://localhost:8000
```

Opening `index.html` straight from disk will not load the data, because browsers block `fetch` on `file://`.

If claude.com changes its page layout, `build_data.py` stops with "catalog not found" instead of writing partial data.
