# Oguri Animated Wallpaper Daemon

Technical and operational reference for `oguri`, an animated wallpaper daemon for Wayland compositors implementing the `wlr-layer-shell` protocol.

---

## 1. Overview & Architecture

`oguri` is a lightweight Wayland wallpaper daemon built using `cairo`, `gdk-pixbuf-2.0`, and `wayland-client`. It renders animated GIFs and static images directly to the desktop background layer via the Wayland `zwlr_layer_shell_v1` protocol.

* **Upstream:** `https://github.com/vilhalmer/oguri`
* **Installed Package:** `oguri-git` (AUR)
* **Binaries:**
  * `/usr/bin/oguri`: The main layer-shell wallpaper daemon.
  * `/usr/bin/ogurictl`: Runtime IPC client communicating over `$XDG_RUNTIME_DIR/oguri`.
  * `/usr/bin/oguri-swaybg`: Wrapper for drop-in `swaybg_command` replacement if desired.

### Wayland Layer Shell Integration

`oguri` attaches to the `ZWLR_LAYER_SHELL_V1_LAYER_BACKGROUND` surface with exclusive zone `-1`. When running on Sway:
* It maps over the compositor's existing static background (e.g. Sway's built-in background or `swaybg`).
* When terminated, its background layer surface is destroyed immediately, uncovering the underlying static wallpaper without requiring compositor restart or screen blanking.

---

## 2. Configuration (`~/.config/oguri/config`)

The configuration file follows an INI-style structure.

> [!IMPORTANT]
> The INI parser in `oguri` (`config.c`) requires strict formatting: property keys and values must **not** contain surrounding whitespace around the `=` delimiter. For example, use `scaling-mode=fill`, never `scaling-mode = fill`.

### Configuration Options

```ini
[output *]
image=~/.local/share/oguri/oguri-cap.gif
filter=best
scaling-mode=fill
anchor=center
```

* `image`: Path to the image or animated GIF. Supports `~` expansion.
* `scaling-mode`: Fitting mode:
  * `fill` (default): Scales image to cover display, cropping edges if aspect ratio differs.
  * `stretch`: Distorts image to fill dimensions.
  * `tile`: Repeats image across display.
* `anchor`: Positioning anchor: `center`, `top`, `bottom`, `left`, `right`, or compounds like `top-left`.
* `filter`: Cairo scaling filter: `best`, `good`, `fast`, `nearest`, or `bilinear`.
* Output targeting: Specific connector names (e.g., `[output eDP-1]`) or wildcard `[output *]`.

---

## 3. Operational Lifecycle & Zero-Idle Policy

In alignment with system design principles (`docs/system/system-philosophy.md`), continuous background animation loops incur frame timer wakeups (`timerfd`) and memory buffer caching per frame. Therefore, `oguri` is managed as an **on-demand** utility rather than a persistent startup daemon:

* Service unit `oguri.service` is installed under `~/.config/systemd/user/oguri.service` with `WantedBy=graphical-session.target`, but is left **disabled** by default.
* Users can activate or deactivate animated wallpaper playback interactively using `oguri-wallpaper`.

### Usage Reference (`oguri-wallpaper`)

`~/.local/bin/oguri-wallpaper` automates lifecycle management, IPC socket readiness, configuration persistence, and static fallback restoration:

* Set animated wallpaper:
  ```sh
  oguri-wallpaper /path/to/animation.gif [fill|stretch|tile] [filter] [anchor]
  ```
* Toggle on/off:
  ```sh
  oguri-wallpaper --toggle
  ```
* Stop and restore static wallpaper:
  ```sh
  oguri-wallpaper --stop
  ```
* Check active status:
  ```sh
  oguri-wallpaper --status
  ```

### Direct `ogurictl` Commands

When `oguri` is active, runtime modifications take effect without reloading the daemon:

```sh
ogurictl output '*' --image /path/to/animation.gif --scaling-mode fill --filter best
```

---

## 4. Verification & Testing

* **Binary verification:** `/usr/bin/oguri` and `/usr/bin/ogurictl` built from AUR `oguri-git`.
* **Systemd user lifecycle:** `systemctl --user start oguri` launches `oguri` with active IPC socket at `/run/user/1000/oguri`.
* **IPC round-trip:** `ogurictl output '*' --image ...` commands successfully processed.
* **Stop behavior:** `oguri-wallpaper --stop` stops `oguri.service` and executes `swaymsg output "*" bg ...` to restore the pre-existing wallpaper from `~/.config/current_wallpaper`.
