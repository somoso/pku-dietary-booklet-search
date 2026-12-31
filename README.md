# PKU food finder

A searchable traffic-light food list for people with PKU, built from the NSPKU
*Dietary Information Booklet* (2026). Static site: Vite, React and TypeScript.

## Setup

With [mise](https://mise.jdx.dev/getting-started.html) installed, this downloads the
right Node and Python and then the project's packages:

```bash
mise trust
mise install
mise run setup
mise run dev     # local site
```

`mise tasks` lists the other shortcuts. Without mise, use Node 22.12 or newer:

```bash
npm install
npm run dev      # local site
npm test         # data and search checks
npm run build    # output in dist/
```

## From PDF to JSON

With mise, `mise run data path/to/booklet.pdf` does both steps. By hand:

```bash
pip install -r scripts/requirements.txt
python3 scripts/extract.py path/to/booklet.pdf   # -> data/raw.json, exactly as printed
python3 scripts/build_foods.py                   # -> src/data/foods.json, used by the site
```

- `scripts/curation.py` holds every manual decision: repairs to layout slips in the
  booklet, clearer names, search terms, notes with page numbers, and foods mentioned
  only in running text. Edit it to change the data, not `foods.json`.
- Listed weights and colours always come from `raw.json`. The build fails if a printed
  row is not accounted for.
- The PDF is git-ignored because it is NSPKU copyright.

Each food in `foods.json`:

| Field | Meaning |
| --- | --- |
| `light` | `red`, `amber` or `green` |
| `exchange` | Amber only. `measured` has the `amount`, `unit` and any `state` ("raw weight") for one exchange. `label` means the booklet gives no fixed weight. |
| `notes` | Booklet advice, each with its page number |
| `conditional` | Green only if the product meets the condition in its notes |
| `flag` | Our own remark where the booklet is unclear |

## Photos

`npm run images` downloads freely licensed photos from Wikimedia Commons and saves
the credits, which the site shows with each food. To change a photo, edit
`data/image-titles.json` and run `npm run images -- food-id`. Behind a proxy, set
`NODE_USE_ENV_PROXY=1` first.

## Making changes

The [GitLab project](https://gitlab.com/soheb/pku-dietary-booklet-search) is the main
one, and GitHub is a copy. Open a merge request into `main` on GitLab: `.gitlab-ci.yml`
runs the tests and the build on each one.

## Netlify

Import the repository in Netlify. `netlify.toml` already sets the build command,
publish folder, Node version and headers.
