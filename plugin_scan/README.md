# ClearGlass Plugin Supply-Chain Watch

A live operations-style page that scans every plugin in the public Claude plugin directory. For each plugin it shows where the code comes from, what the plugin can reach, and which plugins a reviewer should look at first. It also fills a small-business team, and a ClearGlass advisory team, with one real plugin per role.

Published copy: https://claude.ai/artifact/XzEiZAgcBrZ3HDNDess9Br. It is private until shared from the page's Share menu.

Marking: TLP:CLEAR. Everything comes from public sources and may be shared freely.

## Files

| File | What it is |
|---|---|
| `index.html` | The page. It loads `plugins.json` from the same folder and d3 7.9.0 from cdnjs. |
| `plugins.json` | The data, built on 2026-11-19: 534 plugins. |
| `build_data.py` | Rebuilds `plugins.json` from the sources below. It uses the Python standard library only. |

## Sources

1. https://claude.com/plugins. The page embeds its full catalog: title, slug, description, install count, maker and verified flag. On 2026-11-19 it listed 534 plugins. 228 of them show no install count.
2. Anthropic's official marketplace files: `.claude-plugin/marketplace.json` in `claude-plugins-official`, `knowledge-work-plugins`, `financial-services-plugins`, `life-sciences` and `claude-code`. They give each plugin's category, author and code source. Renamed plugins are resolved through the file's `renames` map.

## What the page derives

| Field | Rule |
|---|---|
| Provenance | `anthropic`: a folder in the Anthropic repository that lists it. `vendored`: a partner folder kept in that repository. `external`: the vendor's own git repository, with ref and commit. `unlisted`: in none of the official files. |
| Reach | Read from the plugin's own wording: commands, secrets, money, customer data, databases, cloud, code, browser, messaging, files. It can miss things or over-match. |
| Review score | A triage order for a human reviewer, not a finding. In no official file +2. Outside or third-party code +1. No commit pin +1. Not verified +1. Reaches commands, secrets or money +2 each; customer data, databases, cloud or browser +1 each, with a cap of 4. 100k+ installs +2, 10k+ +1. Plugins scoring 5 or more go into the review queue. |
| Role picks | A plugin is a candidate when a role term appears in its title, slug or maker. The most-installed candidate wins. |

Snapshot on 2026-11-19:

- Provenance: 71 in Anthropic's repo, 16 third-party code in Anthropic's repo, 262 in outside repos (all pinned to a commit), 185 in no official file.
- Review queue: 22 plugins.

## Using the page

- **Lens:** colors the graph by category, provenance, reach or review priority.
- **Query bar:** press `/` to focus it. It accepts `cap:exec,secrets`, `pv:unlisted`, `maker:google`, `cat:security`, `repo:stripe`, `file:official`, `verified:no`, `pinned:yes`, `installs>=10000`, `score>=5` and free text. Put `-` before a term to negate it.
- **Copy CSV:** copies the current matches, with provenance, commit, reach and score factors.

## Refresh the data

```bash
cd plugin_scan
python3 build_data.py        # fetches every source and rewrites plugins.json
python3 -m http.server 8000  # then open http://localhost:8000
```

Opening `index.html` straight from disk will not load the data, because browsers block `fetch` on `file://`.

If claude.com changes its page layout, `build_data.py` stops with "catalog not found" instead of writing partial data.
