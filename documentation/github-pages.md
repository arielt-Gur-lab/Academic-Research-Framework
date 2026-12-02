# Publish the research guide

The dashboard works offline by opening `dashboard/index.html`. Its generated HTML library
contains canonical instructions and recorded public validation evidence; it never runs analyses.

For a public GitHub Pages deployment:

1. Review the generated dashboard for publication, including embedded evidence and source text.
2. Push the reviewed sources and `.github/workflows/pages.yml` to the repository.
3. In repository Settings → Pages, select GitHub Actions as the build source.
4. Run **Publish research guide** from Actions. The deployment job reports the actual public URL.
5. Open that URL and verify research tasks, search, copy actions and source links.

The build includes the worked demonstrations, their synthetic input/result JSON, and the offline evidence-flow diagram. No extra hosting service is required.

Only `dashboard/` is uploaded. Private run directories, `.venv`, raw research inputs and the
full repository are not published by this workflow. Do not place private data in canonical
sources or validation reports consumed by the dashboard builder. Repository/organization
policy may require an administrator to enable Pages or approve the environment.

The workflow deploys reviewed pushes to main and also supports manual dispatch. A local rebuild never publishes changes. A prepared workflow is
not proof of a live deployment. Hosting permissions and the resulting URL must be verified
in GitHub before advertising the dashboard as publicly available.

Reference: [GitHub custom Pages workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).
