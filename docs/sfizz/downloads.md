---
title: Downloads
---
`sfizz` {{ sfizz_release.version }} - [released] on {{ sfizz_release.date }}

<h2><i class="fab fa-linux fa-fw"></i>Linux</h2>

Archives of the development version, for the distributions with glibc 2.28 or later.
They may be unstable. You can also [build] the stable version from source.

<a
  class="btn btn-warning"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/nightly/sfizz-nightly-linux.tar.gz"
  role="button">
  64-bit Current
</a>
<a
  class="btn btn-warning"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/nightly/sfizz-nightly-linux-arm64.tar.gz"
  role="button">
  64-bit ARM Current
</a>

<h2><i class="fab fa-windows fa-fw"></i>Windows</h2>

Installers for Microsoft Windows 7 and up, all 64-bit and 32-bit editions.

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-win64.exe"
  role="button">
  64-bit
</a>
<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-win32.exe"
  role="button">
  32-bit
</a>

<h2><i class="fab fa-apple fa-fw"></i>macOS</h2>

Universal macOS package, for 64-bit Intel and Apple Silicon.

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-macos.pkg"
  role="button">
  Universal
</a>

<h2><i class="fab fa-github fa-fw"></i>Source code</h2>

Archive of the source code, available under a free software license.

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}.tar.gz"
  role="button">
  Library source archive
</a>

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}.tar.gz"
  role="button">
  Plugins source archive (library included)
</a>


[build]:    development/build/index.md
[released]: https://github.com/sfztools/sfizz/releases/tag/{{ sfizz_release.version }}
