# Changelog

All notable changes to this project, taken from the commit history.

## Unreleased

## v4.4.4 - 2026-12-26

- Gave every app page its own title, description and canonical link in all five languages

- Removed the noindex header from the repository's copy of the app proxy block

## v4.4.3 - 2026-12-26

- Fixed a garbled French sentence about the perceptron and two German spellings

## v4.4.2 - 2026-12-26

- Brought the repository's copy of the app proxy block in line with the live security headers
- Fixed training animations jumping back to step 0 on a busy server
- Added a content security policy to the landing pages
- Used American spelling in the English texts and added missing commas in the French and Spanish ones

## v4.4.1 - 2026-12-26

- Let the app open /de, /en, /fr, /es and /it addresses in that language, also with a page name

## v4.4.0 - 2026-12-26

- Offered the landing site in English, German, French, Spanish and Italian with one address per language
- Offered the app in the same five languages with a language menu
- Showed English screenshots on the non-German pages
- Stopped the app from accepting connections from other websites
- Set up the local environment with the same Python as production
- Added the German terms and worked examples that people search for

## v4.3.0 - 2026-12-25

- Reworked the look of the app and landing page
- Ignored the browser automation scratch folder
- Versioned the stylesheet and script links so a deploy is picked up without waiting for the browser cache
- Added a system, light and dark theme switch to every page and made the hero chart follow it
- Redesigned the landing and article pages as a light figure-plate layout with real app screenshots, self-hosted Source fonts and a dark variant
- Updated the VPS readme with the new project id
- Made the merge request preview optional so it no longer blocks merging
- Darkened the captions so they pass contrast on the light theme
- Made the narrow top bar one row with an overlay menu, added 8K sizes and switched the contact address
- Tidied the top bar on narrow windows
- Replaced the cut-off thumbnails on the landing page with complete diagrams and retook the perceptron screenshot
- Made charts follow theme changes and grow on large screens, stopped direct links from opening unstyled pages and moved the CI to Python 3.13
- Stopped formulas and tables from being cut off on phones and reframed the screenshots
- Fixed the broken formulas and low contrast labels, retook the screenshots and tidied the article pages
- Made the footer link finger sized on touch screens and shortened article lines
- Fixed layout faults found across all screen sizes: large screens scale up, values no longer truncate, the header fits small and mid widths and touch targets follow the pointer
- Made the phone menu entries finger sized and hid the heading link icons on touch screens
- Gave phones full-size tap targets, limited line length, scaled text up on TVs and brought the README up to date
- Turned the hero figure into a gradient descent instrument, gave phones the page links back, added light and dark screenshots and corrected claims the app never met
- Moved the app settings next to the charts, added light and dark themes matching the website, redrew only the chart during playback and shipped the theme config in the Docker image
- Bump python from 3.12-slim to 3.13-slim in the docker group (#7)
- Added the shared Security workflow (#6)
- Switched the views badge to the visitor count that leaves me out (#5)
- Added an anonymous views counter badge to the README (#3)
- Authenticated the gitleaks release lookup so the install no longer fails on rate limits (#2)
- Added a gitleaks secret scan workflow (#1)

## v4.2.2 - 2026-11-21

- Pointed the repository links, image names and preview config at the renamed ml-visualizer project
- Pointed the landing page source links at the real repository path

## v4.2.1 - 2026-11-15

- Raised the perceptron preset to 6 epochs because 5 stopped at 50 percent accuracy, with a test that keeps the preset solving AND
- Added four static explanation pages with real German content so the algorithms are indexable, and linked them from the landing page and sitemap
- Marked the Streamlit app host noindex because Google only sees an empty shell there

## v4.2.0 - 2026-11-13

- Deploy to the VPS instead of Azure Container Apps
- Restructured README with real captures and corrected stale deploy claims
- Add MIT License

## v4.0.1 - 2026-08-03

- Fix accessibility contrast, sticky-header bug, and revoke a leaked API token

## v4.1.0 - 2026-07-12

- Refactor styles and improve visual consistency across the application

## v4.0.0 - 2026-07-02

- Add landing page files including favicon, index, robots.txt, sitemap, and styles; implement GitLab CI/CD for pages deployment

## v3.0.0 - 2026-07-02

- Add artifacts for production deployment report with expiration
- Replace apt-get with tdnf for tool installation in CI/CD pipeline

## v2.2.4 - 2026-05-19

- Removed double "Verlauf der Schritte"

## v2.2.3 - 2026-05-19

- Removed the explanation section to focus on the visualization and data presentation.

## v2.2.2 - 2026-05-19

- Fixed gradient descent animation and controls, improved code structure and readability

## v2.2.1 - 2026-05-18

- Fixed layout issues in perceptron page and updated README version info
- Corrected css

## v2.2.0 - 2026-04-11

- Fixed responsive layout and added form for training config in neuronal-net.py, added animation controls and state management in knn-visualize.py, added animation controls and caching for gradient descent history in gradient-descent.py, removed redundant page config from homepage.py.
- Fixed neuronal network page, added session state for gradient descent step, added data table with history of steps, added final metrics for gradient descent, added caption to gradient descent page, fixed paths in pyproject.toml, updated footer year to be dynamic

## v2.1.3 - 2026-01-19

- Corrected test-case back
- Corrected test-cases

## v2.1.2 - 2026-01-19

- Removed the v

## v2.1.1 - 2026-01-19

- Updated correct use of docker-registry
- Corrected variables
- Added validation base to every git commit tag

## 2.3.5 - 2026-01-19

- Updated correct use of correct property for username
- Added new .gitlab-ci.yml file
- Added manuel for deploy

## 2.2.3 - 2026-01-19

- Added app version

## 2.2.0 - 2026-01-19

- Added docker-build for tag only
- Remove used of semver
- Added production for on tag
- Improved gitlab-ci configuration for python project

## v2.1.0 - 2026-01-03

- Resolve "Add description and how tos"
- Updated user\_story template
- Made compute-semver only run on staging and main branches

## v2.0.0 - 2025-12-22

- Removed duplicated entry

## v1.0.6 - 2025-12-22

- Fixed creating wrong version tag
- Added more tests
- Removed commit SHA
- Removed commit sha
- Brought pipeline back in
- Fixed version test-case
- Removed pipeline trigger
- Added better Staging
- Added check for correct version
- Added versioning build-args to docker build
- Removed icon from app

## v1.0.5 - 2025-12-19

- Added version tag and removed obsolete jobs
- Switched to aca
- Added check for new vars
- Corrected dir again..
- Corrected dir for pages
- Correct directory
- Removed test-cases
- Added compute-semver job
- Added new script for ACA
- Moved files
- Enhanced version to 1.0.5
- Enhanced version to 1.0.0
- Added more tests
- Added testing environment
- Enhanced version to 0.0.5
- Updated version to 0.0.1
- Added manual deploy for production/staging environments
- Updated .gitlab-ci.yml
- Added action for deploy-production to start
- Updated tests
- Renamed dockerfile
- Added new deployment method
- Added wait for mr
- Enable Auto DevOps with Azure
- Fix GitLab CI pipeline configuration
- Initialized project
- Configure SAST and Secret Detection in `.gitlab-ci.yml`, creating this file if it does not already exist
- Configure SAST in `.gitlab-ci.yml`, creating this file if it does not already exist
- Initial commit
