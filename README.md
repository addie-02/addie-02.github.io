# addie-02.github.io

Source for Addie Baker's academic website, published with GitHub Pages at
<https://addie-02.github.io>. Built on the [Academic Pages](https://github.com/academicpages/academicpages.github.io)
Jekyll template.

## Where things live

| Folder | Contents |
| --- | --- |
| `_pages/` | Top-level pages (About, Research, Teaching, Talks, Social Media, ...) |
| `_lessons/` | Lecture notes shown on the Teaching page |
| `_publications/`, `_talks/`, `_posts/` | Collections (one Markdown file per item) |
| `_data/navigation.yml` | Header menu links |
| `_config.yml` | Site-wide settings, author sidebar, collections |
| `images/`, `files/` | Images and downloadable files (served at `/images/...`, `/files/...`) |
| `markdown_generator/` | Optional scripts to generate publication/talk pages from a TSV |

## Running locally (Windows)

One-time setup:

1. Install Ruby with the DevKit: `winget install RubyInstallerTeam.RubyWithDevKit.3.3`
2. Open a new terminal in this folder and run `bundle install`

Each time you want to preview:

```powershell
bundle exec jekyll serve -l -H localhost
```

Then open <http://localhost:4000>. Pages reload automatically when you edit Markdown/HTML;
restart the server after changing `_config.yml`.

## Running with Docker (alternative)

```bash
docker compose up
```

The site is then available at <http://localhost:4000>. VS Code users can also use
**Dev Containers: Reopen in Container**.

## Rebuilding the JavaScript bundle (rarely needed)

`assets/js/main.min.js` is committed. Only if you edit `assets/js/_main.js` do you need Node.js:

```bash
npm install
npm run build:js
```

## Licence

MIT; the theme derives from [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) © 2016 Michael Rose.
