# Intrajectory

Static personal site hosted on GitHub Pages at https://intrajectory.ir.

## Editing

Run `python3 build.py` from the repository root to regenerate the static HTML pages, sitemap and robots.txt. No Python dependencies or JavaScript framework are needed. The section data and initial project entries are in `build.py`. Add content there (or extend the generator with dedicated templates for individual notes) rather than editing generated pages directly. Each page has a real directory URL. Use `python3 -m http.server 8000` from the repository root for local preview.

- `styles.css`: shared palette, typography, responsive layouts.
- `navigation.js`: collapsible internal sidebar.
- `orbit.js`: existing orbital simulation, adapted to the new palette and control.
- `fonts/`: self-hosted Inter and Geist Mono; their licenses are included.
- `CNAME`: custom domain; keep it intact.

The handwritten wordmark, detailed notebook content, philosophy layout and advanced motion are deferred. Mathematics, Physics and Astronomy display a simple not-implemented notice until substantive notebook content is ready.
