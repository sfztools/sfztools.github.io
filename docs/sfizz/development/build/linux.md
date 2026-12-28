---
title: "Linux Build"
---
On this page we specify the required packages on Debian / Ubuntu and Fedora
(based) distributions for reference, but unfortunately we can't cover all systems.
See the [Build] page for the commands.

## Plugins and standalone application

### Ubuntu / Debian

```sh
sudo apt install \
build-essential \
cmake \
git \
ninja-build \
libasound2-dev \
libdbus-1-dev \
libfontconfig1-dev \
libx11-dev \
libxcb1-dev \
libxcb-present-dev \
libxcursor-dev \
libxrandr-dev
```

### Fedora

```sh
sudo dnf install \
gcc-c++ \
libstdc++-static \
cmake \
git \
ninja-build \
alsa-lib-devel \
dbus-devel \
fontconfig-devel \
libX11-devel \
libxcb-devel \
libXcursor-devel \
libXrandr-devel
```

The window of the plugins needs a [Vulkan] driver.

## Library

The library only needs a compiler, CMake, Git and Ninja.
The [JACK] client, which is built by default, also needs the JACK Audio Connection Kit
library: `libjack-jackd2-dev` for Debian and Ubuntu, `jack-audio-connection-kit-devel`
for Fedora. Configure with `-DSFIZZ_JACK=OFF` to build without it.

The default build uses the bundled `dr_libs` library for audio samples management.

If building with `libsndfile`, Debian and Ubuntu provide a `libsndfile1-dev`
package, `libsndfile-devel` for Fedora.

## JACK Standalone Client

The program is `sfizz_jack`, in the subdirectory `clients` of the build directory.
It will forcefully connect to the system output,
and open an event input in JACK for you to connect a midi capable software
or hardware (e.g. `jack-keyboard`).
If no JACK server is already started it will start one with basic options.


[Build]:  index.md
[JACK]:   https://jackaudio.org
[Vulkan]: https://www.vulkan.org/
