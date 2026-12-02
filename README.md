# Vyro themes

Calm session themes for Ignition Perspective, inspired by modern product pages: soft cards instead of frames, rounder corners, big clear type, pill buttons and tabs, and thin scrollbars that only show on hover. Every built-in Perspective component is styled, in light and dark.

| vyro-light | vyro-dark |
| --- | --- |
| ![Every Perspective component in vyro-light](images/gallery-light.png) | ![Every Perspective component in vyro-dark](images/gallery-dark.png) |

| Session theme | Page | Component margin |
| --- | --- | --- |
| `vyro-light` | `#f5f5f7` with white cards | 5px |
| `vyro-dark` | `#000000` with `#1c1c1e` cards | 5px |
| `vyro-tight-light` | as vyro-light | 2px |
| `vyro-tight-dark` | as vyro-dark | 2px |

Tested on Ignition 8.1.55 and 8.3.10. Made by [42 App Lab](https://42applab.com), main developer Y. Khalil, [MIT License](LICENSE). They pair with the [Vyro Charts](https://github.com/42applab/vyro-charts) module, whose `look` prop takes its chart colors from these themes ([live demo](https://42applab.com/apps/vyro/demo/)).

**Download** from the [latest release](https://github.com/42applab/vyro-themes/releases/latest): `vyro-themes-1.0.0-ignition-8.1.zip` or `vyro-themes-1.0.0-ignition-8.3.zip`, ready to unzip into the Gateway's themes folder.

**What is styled:** buttons, one-shot and multi-state buttons, links; text, password, numeric and text area fields; dropdowns and their lists; checkbox, radio, toggle and slider; date and time inputs and pickers; tables, trees, tag browse tree, menus and accordion; tabs and dashboards; popups, context menus and tooltips; file upload, signature pad, video and progress; the built-in charts' text and backgrounds; and the browser's scrollbars (no track, thin thumb on hover).

![The Vyro Charts demo on vyro-dark](images/demo-overview-dark.png)

## What is in this repo

```
themes/           copy the contents of this folder into the Gateway themes folder
  vyro-light.css  vyro-dark.css  vyro-tight-light.css  vyro-tight-dark.css
  vyro-light/     vyro-dark/     vyro-tight-light/     vyro-tight-dark/
  vyro/components.css      the shared component rules
style-classes/    two optional card classes for a project
  container-card/
  container-card-strong/
```

## Install on Ignition 8.1

1. Find the Perspective themes folder on the Gateway. It is inside the Ignition data folder:

   `<Ignition>/data/modules/com.inductiveautomation.perspective/themes/`

   | System | Usual location of `<Ignition>` |
   | --- | --- |
   | macOS | `/usr/local/ignition` |
   | Linux | `/usr/local/bin/ignition` |
   | Windows | `C:\Program Files\Inductive Automation\Ignition` |

   The folder already holds `light/`, `dark/` and a few `.css` files from Inductive Automation. Leave those as they are.

2. Unzip `vyro-themes-1.0.0-ignition-8.1.zip` from the [latest release](https://github.com/42applab/vyro-themes/releases/latest) into that folder, or copy everything inside this repo's `themes/` folder into it. On macOS or Linux:

   ```bash
   cp -R themes/. "/usr/local/ignition/data/modules/com.inductiveautomation.perspective/themes/"
   ```

   The four `.css` files must sit directly in the themes folder, next to `light.css` and `dark.css`.

3. Open the Designer and look at the session theme list (Session Props → `theme`). If the four `vyro` names are not there, restart the Gateway.

4. Choose a theme. Set `session.props.theme` to one of the four names, or switch from a script:

   ```python
   system.perspective.setTheme("vyro-dark")
   ```

## Install on Ignition 8.3

8.3 keeps each theme as a resource folder. Unzip `vyro-themes-1.0.0-ignition-8.3.zip` from the [latest release](https://github.com/42applab/vyro-themes/releases/latest) into `<Ignition>/data/config/resources/core/com.inductiveautomation.perspective/themes/`, or build the folders from this repo and copy them there:

```bash
python3 tools/build_83_themes.py
cp -R dist/8.3/vyro-light dist/8.3/vyro-dark "<Ignition>/data/config/resources/core/com.inductiveautomation.perspective/themes/"
```

On Linux and in Docker the copied folders must belong to the `ignition` user. Restart the Gateway (or let it scan its config resources), then pick `vyro-light` or `vyro-dark` as the session theme. The 8.3 folders include the shared component rules, so nothing else is needed.

## Build a page with the Vyro look

Style classes for pages with big type and soft cards. Type the name, without `psc-`, into a component's style classes:

| Class | Use it on |
| --- | --- |
| `vyro-page` | the view root: the page color behind the cards |
| `vyro-card` | a flex container: a raised card (soft shadow in light, grey fill in dark) |
| `vyro-card-hero` | with `vyro-card`: a large card with bigger corners and padding |
| `vyro-glass` | a translucent bar, for tab bars and floating toolbars |
| `vyro-pill` | a full-round box for a group of small controls |
| `vyro-hero`, `vyro-title`, `vyro-eyebrow`, `vyro-lead`, `vyro-caption` | labels: text sizes from 56px down to 12px |
| `vyro-stat` | a big number; add `vyro-grad-1` … `vyro-grad-5` for a gradient |
| `vyro-good`, `vyro-bad` | small green or red trend text |

A card with a big number and a chart, in ten lines of a view:

```text
Flex container (column)        style classes: vyro-card
├─ Label  "Power output"       style classes: vyro-caption
├─ Label  "148.9 MW"           style classes: vyro-stat vyro-grad-1
├─ Label  "+2.6% last hour"    style classes: vyro-good
└─ Vyro chart                  props.look = {"preset": "vyro"}
                               props.data = your tag history binding
                               props.options = {"plugins": {"legend": {"display": false}}}
```

Colors for your own components come from the theme variables: `var(--vyro-card-raised)`, `var(--vyro-radius-card)`, `var(--vyro-chart-1)` … `var(--vyro-chart-8)`, `var(--vyro-good)`, `var(--vyro-bad)`. Do not put `vyro-glass` on a container that holds a slider or a popup-like child: a blurred box moves fixed children and breaks slider dragging.

## Theme gallery

`tools/gallery/build_gallery.py` builds a Perspective view with every built-in component, from Perspective's own component definitions, and a theme switcher. Use it to check a theme change on all components at once.

## Card classes (optional)

Flex containers are transparent under these themes. Two style classes lift a container off the page:

| Class | Fill |
| --- | --- |
| `container-card` | `--vyro-card` |
| `container-card-strong` | `--vyro-card-strong` |

The look comes from the theme, so the classes work as soon as the name is on a component. To make them show in the Designer's style class list, copy the two folders into a project:

```bash
cp -R style-classes/. "/usr/local/ignition/data/projects/<project>/com.inductiveautomation.perspective/style-classes/"
```

Then update the project in the Designer. The Gateway also picks up the new files on its next project scan.

To drop the margin on one component, set its style `margin` to `0`.

## Update

Copy the `themes/` contents again. An open session shows the change after a browser refresh.

## Remove

Switch every project off the Vyro themes first. Then delete the four `vyro-*.css` files and the five `vyro*` folders from the Gateway themes folder.

## How it works

[themes/vyro/VYRO-THEMES.md](themes/vyro/VYRO-THEMES.md) records the design choices, the palettes, what `components.css` restyles, and the Perspective theming rules the themes depend on.

The themes use the fonts already on the viewer's device. No font files are included.
