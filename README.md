# karthik0042.github.io

Karthik R's website: https://karthik0042.github.io (Jekyll, based on the Academic Pages theme). Pushing to `master` publishes the site.

| To change | Edit |
|---|---|
| Project cards | `_data/projects.yml` |
| Project stories (`/work/<key>/`) | `_work/<key>.md`, then `page: /work/<key>/` on the card in `_data/projects.yml` |
| Preprints | `_data/publications.yml` |
| Experience timeline (also used on the CV) | `_data/experience.yml` |
| CV education, skills, awards | `_data/cv.yml` |
| Beyond the Lab | `_data/interests.yml` (card pictures: `image`, a file in `images/`) |
| Menu labels | `_data/navigation.yml` and the titles in `_data/dna_hotspots.yml` |
| Home page introduction | the top of `_pages/about.md` |
| Course notes | `_courses/<code>.md` (`objectives`, `learnings`, `projects`, `resources`), plus `sitemap: true` so search engines list the page |
| Video summaries | `summary` in `_videos/*.md` |
| CV download | add a PDF at `files/cv.pdf` and the CV page links to it |

Project stories can use three includes, with examples at the top of each file: `figure.html`, `clip-pair.html` and `stat-row.html` in `_includes/`. Pictures go in `images/work/`. Clips go in `assets/video/` as `<name>.mp4` with a poster `<name>.jpg`, 256 by 256 pixels.

Courses without notes or a project appear as plain text. Their pages still exist at the old addresses but are hidden from search engines.

Run it locally with `bundle install` and `bundle exec jekyll serve`.

Banner and card images in `images/renders/` were made in Blender, including the hobby cards (`hobby-*.jpg`). The scripts are in `tools/blender/`.
Third-party code in `assets/lib/` keeps its own licences.
The original template files (demo pages, sample papers, talk map, large original photos) are kept in the repo but not published, through `exclude:` in `_config.yml`.
