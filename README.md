# Future Ride

A responsive electric-bike storefront built with HTML, CSS, JavaScript, and a small Python static-site generator. GitHub Pages serves the generated files; it does not run a Python web server.

## Preview locally

```sh
python3 build.py
python3 -m http.server 8000 --directory dist
```

Then open `http://localhost:8000`.

## Add model photos

Place optional JPG product photos in `site/assets/` with these exact names:

- `enova.jpg`
- `emax.jpg`
- `elite.jpg`
- `ego.jpg`

The Python build copies these into the published site and uses them in place of the temporary model illustrations. The hero image is currently a remotely hosted Unsplash photo and can be changed in `site/styles.css`.

## Contact enquiries

The enquiry form opens a prefilled email draft; it does not send data to a server. Before publishing, replace the example address by setting the `FUTURE_RIDE_EMAIL` environment variable when building, or edit the `SALES_EMAIL` default in `build.py`. Set the matching repository variable in GitHub as well so Actions uses the real address.

## Publish on GitHub Pages

1. Push this repository to GitHub on the `main` or `master` branch.
2. In repository **Settings → Pages**, choose **GitHub Actions** as the build and deployment source.
3. Under **Settings → Secrets and variables → Actions → Variables**, add `FUTURE_RIDE_EMAIL` with your sales email address.
4. The workflow at `.github/workflows/pages.yml` builds the site and deploys `dist/` on every push to either branch. You can also start it manually from the Actions tab.