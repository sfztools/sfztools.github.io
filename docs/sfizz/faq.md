---
title: FAQ
---
## SFZ

### What is it, where and how to

**Q: What is SFZ? Where I can find some documentation? I would like to make my own instrument.**

**A**: You can find the documentation and tutorials on the [sfzformat] website.

**Q: Are there some instruments that I can test with sfizz?**

**A**: There are various websites where to get free and commercial instruments,
some of the free ones are linked from here, like [sfzinstruments] and [freepats].

### Supported by sfizz

**Q: Which opcodes are supported by sfizz?**

**A**: The opcode support table can be found [here].
It has also some [search filters]:
- by query string
- by version
- by status (supported, unsupported and work in progress)
- by categories

## Plugins

### Linux

**Q: I can't load any sfz or scala file, selecting the menu / clicking the
button does nothing.**

**A**: The file dialog needs a desktop portal (the package `xdg-desktop-portal`
and the one for your desktop), `zenity` or `kdialog`. Install one of them,
or drop the file on the window of sfizz.
The versions before 2.0 only use `zenity`.

**Q: The window of sfizz doesn't open, or tells that Vulkan is not available.**

**A**: The window needs a [Vulkan] driver, which depends on your graphics card.
On Debian and Ubuntu, the package `mesa-vulkan-drivers` has most of the free ones.


[freepats]:       https://freepats.zenvoid.org/
[sfzformat]:      https://sfzformat.com/
[sfzinstruments]: https://sfzinstruments.github.io/
[here]:           development/status/opcodes/index.md
[Vulkan]:         https://www.vulkan.org/
[search filters]: https://github.com/sfztools/sfztools.github.io/wiki/Opcode-Support-Table-Filters
