---
title: Web Pages
---
[sfizz-webaudio] plays SFZ instruments in a web page, with nothing to install for the visitors.
Press Start or a key below, and change the text while it plays:

<div><sfizz-player><textarea>
<control>
set_hdcc1=0.6 label_cc1=Cutoff

<global>
cutoff=200 cutoff_cc1=7200
resonance=6 ampeg_release=0.3

<region> sample=*saw
</textarea></sfizz-player></div>

<script type="module" src="https://sfztools.github.io/sfizz-webaudio/sfizz-player.js"></script>

There are [more examples], with samples and keyswitches.

## Share an instrument

There is no page to write for a whole instrument. Give the address of its SFZ file to the
[instrument player], such as one on GitHub:

```text
https://sfztools.github.io/sfizz-webaudio/player.html?sfz=https://github.com/studiorack/avl-drumkits/blob/main/Black_Pearl_5pc.sfz
```

[Try it][AVL drum kit]. The samples load in full before the instrument plays,
so this is better for small instruments and drum kits than for those of several gigabytes.

## Add a player to your page

Add the script once, and a `<sfizz-player>` for each example:

```html
<script type="module" src="https://sfztools.github.io/sfizz-webaudio/sfizz-player.js"></script>

<sfizz-player><textarea>
<region> sample=*saw cutoff=500 cutoff_cc1=6000
</textarea></sfizz-player>
```

To play samples, give their folder with `base`. It can be on your site, or on GitHub:

```html
<sfizz-player base="https://github.com/studiorack/avl-drumkits/tree/main/Samples"><textarea>
<region> sample=38-PearlSnare-5.flac
</textarea></sfizz-player>
```

To play an SFZ file instead of a text, give its address with `src`:

```html
<sfizz-player src="instruments/piano.sfz"></sfizz-player>
```

Any static host works, GitHub Pages included. If the samples are on another site,
it has to [allow yours][CORS] to read them, as GitHub does.

## In Markdown

With the script in the page, the code blocks with the language `sfz-play` become players:

````markdown
```sfz-play
<region> sample=*saw cutoff=500 cutoff_cc1=6000
```
````

## In your own application

The `Engine` class has no user interface, and connects to your Web Audio graph:

```js
import { Engine } from 'https://sfztools.github.io/sfizz-webaudio/engine.js';

const engine = await Engine.create();
await engine.context.resume(); // from a click or a key
await engine.load('https://example.com/instrument.sfz');

engine.noteOn(60, 0.8);
engine.noteOff(60);
```

The addresses above always have the last version. To keep one, copy the files to your site.
The [README] tells which ones, and describes all the attributes, functions and events.


[AVL drum kit]:      https://sfztools.github.io/sfizz-webaudio/player.html?sfz=https://github.com/studiorack/avl-drumkits/blob/main/Black_Pearl_5pc.sfz
[CORS]:              https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS
[instrument player]: https://sfztools.github.io/sfizz-webaudio/player.html
[more examples]:     https://sfztools.github.io/sfizz-webaudio/
[README]:            https://github.com/sfztools/sfizz-webaudio#readme
[sfizz-webaudio]:    https://github.com/sfztools/sfizz-webaudio
