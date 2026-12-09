# Room Signals

Compact open-source SVGs for saying whether you're available, what helps you
take part in a room, and how you're doing. Artwork by **TheCryptoDonkey**.

<p>
  <img src="icons/available.svg" width="54" height="54" alt="Available">
  <img src="icons/busy.svg" width="54" height="54" alt="Busy">
  <img src="icons/text-works-better.svg" width="54" height="54" alt="Text works better">
  <img src="icons/happy-stimming.svg" width="54" height="54" alt="Happy stimming">
  <img src="icons/small-win.svg" width="54" height="54" alt="Small win">
  <img src="icons/neurodivergent.svg" width="54" height="54" alt="Neurodivergent">
</p>

[Download the latest release](https://github.com/TheCryptoDonkey/room-signals/releases/latest/download/room-signals.zip)
or get the [current source ZIP](https://github.com/TheCryptoDonkey/room-signals/archive/refs/heads/main.zip).
Extract the pack and open `index.html` in a browser. The gallery works offline
and includes light and dark size comparisons and an interactive roster preview.

## Use the icons

Pick a file from [icons](icons/) or use [manifest.json](manifest.json) for
stable IDs, labels and paths. Each SVG is editable, uses a 192 × 192 viewBox,
and has at least 8 px of transparent space around the artwork.

<img src="icons/available.svg" width="20" height="20" alt=""> Available
<img src="icons/text-works-better.svg" width="20" height="20" alt=""> Text works better

Keep the label with the icon. In a roster, a person can choose **Available**
and **Text works better** at the same time. Offer identity badges as optional,
self-described labels. The gold and rainbow infinity designs draw on symbols
used by autistic and neurodiversity communities. See [Aspect's guide](https://www.aspect.org.au/uploads/documents/Education/Classroom_Activity_Pack-WAUD_2024.pdf#page=2)
and the [Autistic Self Advocacy Network's accessibility resources](https://autisticadvocacy.org/resources/accessibility/).

## Contribute

Feedback on how an icon reads at small sizes and whether its label feels right
is welcome in [GitHub Issues](https://github.com/TheCryptoDonkey/room-signals/issues).
Keep icon paths in the manifest in sync with the SVG filenames. To update the
gallery after a change, run:

```sh
python3 tools/build_gallery.py
python3 tools/build_gallery.py --check
```

## Support the work

- [GitHub Sponsors](https://github.com/sponsors/TheCryptoDonkey)
- [Ko-fi](https://ko-fi.com/brays)
- [Geyser](https://geyser.fund/project/forgesworn)
- Lightning address `profusemeat89@walletofsatoshi.com`
- Nostr zaps `npub1mgvlrnf5hm9yf0n5mf9nqmvarhvxkc6remu5ec3vf8r0txqkuk7su0e7q2`

The icons and gallery are released under the [MIT licence](LICENSE).
