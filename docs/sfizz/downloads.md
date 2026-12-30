---
title: Downloads
---
`sfizz` {{ sfizz_release.version }} - [released] on {{ sfizz_release.date }}

These have the CLAP, LV2 and VST3 plugins, the AU plugin on macOS, and the standalone
application. The [nightly release] has the same for the development version,
which may be unstable.

<h2><i class="fab fa-linux fa-fw"></i>Linux</h2>

Archives for the distributions with glibc 2.28 or later.
The ARM one is for 64-bit systems, such as on the Raspberry Pi 4 and 5.
The window of the plugins needs a [Vulkan] driver.

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-linux.tar.gz"
  role="button">
  64-bit
</a>
<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-linux-arm64.tar.gz"
  role="button">
  64-bit ARM
</a>

<h2><i class="fab fa-windows fa-fw"></i>Windows</h2>

For Microsoft Windows 10 and up, 64-bit only. The archive is to put the plugins
in the folders of your choice.

The installer is not signed, so Windows may warn about it.

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-win64.exe"
  role="button">
  64-bit installer
</a>
<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-win64.zip"
  role="button">
  64-bit archive
</a>

<h2><i class="fab fa-apple fa-fw"></i>macOS</h2>

Universal package for macOS 10.15 and up, for 64-bit Intel and Apple Silicon.

The installer is not signed: after trying to open it, allow it in
System Settings > Privacy & Security.

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-macos.pkg"
  role="button">
  Universal
</a>

<h2><i class="fa fa-terminal fa-fw"></i>Command line programs</h2>

The [release of the library] has archives of programs such as `sfizz_render`,
which renders a MIDI file to an audio file, for Linux, macOS and Windows.
Their names start with `sfizz-programs`.

<h2><i class="fab fa-github fa-fw"></i>Source code</h2>

Archives of the source code with its dependencies, available under a free software
license. See how to [build] it.

<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}.tar.gz"
  role="button">
  Library source archive
</a>
<a
  class="btn btn-primary"
  href="https://github.com/sfztools/sfizz-plugins/releases/download/{{ sfizz_release.version }}/sfizz-{{ sfizz_release.version }}-source.tar.gz"
  role="button">
  Plugins source archive (library included)
</a>


[build]:           development/build/index.md
[nightly release]: https://github.com/sfztools/sfizz-plugins/releases/tag/nightly
[released]:        https://github.com/sfztools/sfizz-plugins/releases/tag/{{ sfizz_release.version }}
[release of the library]: https://github.com/sfztools/sfizz/releases/tag/{{ sfizz_release.version }}
[Vulkan]:          https://www.vulkan.org/
