# Third-Party Dependency and Asset Notice

This audit is a release inventory, not a warranty. Verify licenses before
redistributing a package or bundle, especially because dependency versions and
their license metadata can change.

## Project source

The SEGD Python and browser source created for this repository is covered by the
project [MIT License](LICENSE), subject to the copyright and notice requirements
described there.

The MIT License does not make third-party code or assets part of the SEGD
copyright holder's own work.

## Python dependencies

- **setuptools**: declared build-system dependency (`setuptools>=68`) used to
  package SEGD. Setuptools is not MIT source included in the repository. Confirm
  the license of the selected release at build or distribution time.
- **pytest**: optional development/test dependency. The locally inspected
  pytest 9.2.0 metadata declares MIT. Its development dependency chain may
  include other packages:
  - pluggy 1.7.0: MIT metadata
  - iniconfig 2.3.1: MIT metadata
  - packaging metadata inspected locally: Apache-2.0 OR BSD-2-Clause
  - Pygments metadata inspected locally: BSD-2-Clause

The test dependency versions are not currently pinned in `pyproject.toml`,
and this audit did not verify redistribution copies or all transitive license
texts. Before a PyPI or packaged release, resolve the environment and include
the applicable notices required by Apache/BSD license terms.

## Standard-library and browser APIs

SEGD uses Python standard-library modules and browser-standard APIs. No third-
party runtime JavaScript engine or NPM package is currently bundled.

## Bundled assets

- `logo.png` and `docs/logo.png` are copies of the same `1024x1024` image data.
  Despite the `.png` extension, local inspection identifies it as JPEG/JFIF.
  The repository has not established a separate provenance or asset license
  record for this image. Treat the logo as project brand artwork, not as
  automatically MIT-licensed material, until authorized in writing and
  accompanied by appropriate documentation.
- The example games contain source code and generated no bundled sound, image,
  font, or music files. The runtime uses system sans-serif fonts and Canvas.
- The static documentation contains project-authored HTML and the generated
  files in `docs/` unless a future contribution adds third-party assets.

## Missing or unresolved items

1. Record the source and grant/license for the SEGD logo.
2. Pin or lock development dependencies before generating release packages.
3. Add complete redistribution notices for any third-party package that a
   release artifact actually bundles.
4. If third-party assets or dependencies are later added, update this file and
   add applicable license texts before release.
