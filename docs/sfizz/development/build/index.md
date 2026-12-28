---
title: "Build"
---
There are two repositories:

- [sfizz-plugins], formerly `sfizz-ui`, has the plugins and the standalone application.
  It downloads the library when it is configured.
- [sfizz] has the library, the JACK client and the command line programs such as
  `sfizz_render`.

Both of them have a `BUILDING.md` file, which has all the requirements and options:
see [the one of the plugins] and [the one of the library].
This page is a summary for the development version, in the `main` branches.

You need `git`, [CMake], [Ninja] and a recent C++ compiler.
Check the [Linux] page for the packages to install there.
There are no git submodules, except in the version 1.2.3 and the previous ones:
clone these with the options `--recursive --branch 1.2.3`, and follow their own files.

## Plugins and standalone application

On Linux:

```sh
git clone https://github.com/sfztools/sfizz-plugins.git
cd sfizz-plugins
cmake --preset linux
cmake --build --preset linux-release
```

Use the presets `macos` and `macos-release` on macOS,
or `macos-universal` and `macos-universal-release` for both Intel and Apple Silicon.
On Windows, use `windows-x64` and `windows-x64-release`,
from a Developer Prompt of Visual Studio.

By default this builds:

- The CLAP, LV2 and VST3 plugins, with their user interface
- The AU plugin on macOS
- The standalone application

The results are in the directory `build`, in the subdirectory with the name of the preset.
On Linux and macOS, this installs them:

```sh
cmake --install build/linux --config Release
```

To build only the LV2 plugin, without its user interface:

```sh
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
-DPLUGIN_CLAP=OFF \
-DPLUGIN_VST3=OFF \
-DPLUGIN_LV2_UI=OFF \
-DSFIZZ_PLUGINS_STANDALONE=OFF
cmake --build build
```

## Library

```sh
git clone https://github.com/sfztools/sfizz.git
cd sfizz
cmake --preset linux
cmake --build --preset linux-release
```

There are `macos`, `windows-x64` and `windows-x86` presets too.

To use the library in your own program, see also the [API].

### Rendering MIDI files

`sfizz_render` renders a MIDI file with an SFZ file.
To build only this program:

```sh
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
-DSFIZZ_JACK=OFF \
-DSFIZZ_SHARED=OFF
cmake --build build --target sfizz_render
```

Then type `build/clients/sfizz_render --help` for more information.


[API]:           ../../api/index.md
[CMake]:         https://cmake.org/
[Linux]:         linux.md
[Ninja]:         https://ninja-build.org/
[sfizz]:         https://github.com/sfztools/sfizz/
[sfizz-plugins]: https://github.com/sfztools/sfizz-plugins/
[the one of the library]: https://github.com/sfztools/sfizz/blob/main/BUILDING.md
[the one of the plugins]: https://github.com/sfztools/sfizz-plugins/blob/main/BUILDING.md
