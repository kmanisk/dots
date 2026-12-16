# Foto managed launcher fork (GPL-3.0-only)

Maintained fork: https://github.com/kmanisk/Foto (main)
Upstream: https://github.com/SONGOKU00mjk/Foto
Pinned commit c121939acce8e4cd3b2c38708d4daa80bf5a1646 (v0.2.5).
Local patch theme-picker.patch implements the dedicated foto-theme-picker
and foto-bookmark-picker namespaces and coalesces selection animation timers.
Both use the same renderer; the bookmark frontend adds local SVG/PNG icons
and name/hostname search, without network requests. The local --bookmarks
mode parses favorites.list, reads current Fuzzel colors, resolves SVG icons,
locks duplicate launches and emits the selected URL directly in Rust.
No temporary config or Python adapter in the normal bookmark path.
The existing theme picker still uses its Python backend adapter.
The local --desktop mode reads generated palette/scale directly, provides
compact apps/action selectors, scoped pidfd app toggle, configured search
fields, PNG/SVG app previews, stable input order and Tab navigation.
The thin foto-menu wrapper translates only supported action-selector flags;
custom action protocols are translated into the native Foto selector.
Use an isolated source checkout:
    git clone https://github.com/SONGOKU00mjk/Foto.git foto-theme-build
    cd foto-theme-build
    git checkout c121939acce8e4cd3b2c38708d4daa80bf5a1646
    git apply /path/to/theme-picker.patch
    cargo build --release --locked -j 2
Copy target/release/foto to canonical chezmoi
dot_local/libexec/foto-theme/executable_foto after testing.
No package installation or daemon required. The bundled binary is separate
from stock Foto and is invoked by all normal managed Wayland menu paths.
Existing action backends retain responsibility for dispatch. License supplied alongside patch. The user can use
rofi-theme --gtk or --rofi to bypass the native renderer.

The unified local selector protocol adds --custom-key CODE:Chord (10–19),
--multi-select, --no-mouse and --bottom. Native managed query editing
supports word motion/deletion, select-all, copy/paste and one-step undo.
Existing Wayland seats are bound to clipboard/text input at startup.
Normal desktop selectors use Foto; Fuzzel and Rofi remain explicit fallback
packages. Existing action dispatchers own system mutations, not Foto.

Native web search: --web-search --top opens the engine list, with arbitrary
text routed to Google. Engine selection and bang shortcuts route to the
selected provider; Ctrl+E switches engine while preserving the query.
Live autocomplete: Google, YouTube, ArchWiki, Wikipedia, DuckDuckGo,
Amazon India (!a) and Amazon US (!aus). Amazon India uses the Amazon regional
completion endpoint with the Indian marketplace ID. Other engines accept raw
queries without suggesting unrelated providers. Adaptive debounce and at most two
overlapping requests, raw query first, stale results discarded and bounded
32-entry/32 KiB invocation-local cache (see Stage 1.1 release below). Fixed-height six-row top search panel. Rust performs URL
routing and JSON parsing; existing curl provides HTTPS with a two-second
limit and 32 KiB response cap. No Python in the native web-search path.
No network for short queries or HTTP(S) URLs. No new package or service.
Process-picker icon metadata accepts comma-separated fallback names.

Renderer optimization (2026-11-30): borrowed SHM raster, advertised ABGR8888
fast path with ARGB8888 conversion fallback, compositor-frame coalescing,
rapid-navigation animation suppression, deduplicated LRU icon rasters (2 MiB, 128-entry
budget), lazy thumbnail workers, and selective state reads. No new
dependencies. See docs/system/desktop/launchers.md for measurements and test gates.

Pass 4: fork commit 06f83d27ae0828375735023b7dd7009e84e26080. Cumulative patch retains the pinned upstream base. SHM reuse, partial damage, bounded text caches, incremental search, near-size icons and Triangle resampling. Release SHA-256: 9d69bf838400d6f5f6ddbf085162cb1f55410584f74e772583dc7f7cd451b248.

Cold-start release: fork commit eb1979889e42cad2c961d13f235bdf05691626ca; SHA-256 7d64989eea0e578b32782c6c66cb13be392834e1571cb9456d9d8aa59f6fa30b. The cumulative patch remains based on pinned upstream. Invocation-local fontdb loads at most five initial files plus four on-demand fallback files; no system font enumeration. Managed ~/.config/foto/font-file supplies explicit primary and fallback paths; keep it synchronized with the installed fonts. Missing faces use bounded targeted fc-match resolution.

Local preview-row fix on eb19798: list row stride excludes the separate header gap; incomplete rows are not mouse targets. Current binary SHA-256: 910076450184ca8b875490b37e19aa4fa7af8c7388a2645a57a32ce73ccfc001. Cumulative patch includes this uncommitted local fix.

Local icon-context fix on eb19798 (includes preview-row fix): retain existing app lookup, lazily search other standard icon contexts on misses, memoize directory existence, and render monogram previews for missing artwork. Current binary SHA-256: b6ff823fa7d7ae7fae28daff80851519cbccb1571cb3cc6ac6b877390af0ef43.

Local Google-first restoration on eb19798, including earlier row/icon fixes: native web search opens Google prompt directly; Ctrl+E selects another engine. Current binary SHA-256: 62bc6eeac1c70a7e1b50af5e67f8a18ec0f7e2524a166eca811de03649853032.

Local smart application search on eb19798: title-first literal matching, bounded fuzzy and ASCII one-edit typo recovery, metadata fallback only when no title matches. Enabled for native desktop app mode; selector behavior unchanged. Current binary SHA-256: cfb45b7466db6d540e7166f7f3dd11ff9903af325c927cf850271c6ef38220bb.

Local dynamic web search on eb19798: show all engine rows on empty input, switch to default Google autocomplete in the same selector process on typing, and restore engine rows on clear. Current binary SHA-256: f281d8e88a27af5d75895d97ee9459acb018cec080a5f0a07748cb3e7c26443b.

## Earlier release: Stage 1.1 (2026-12-01)

Fork main: https://github.com/kmanisk/Foto/tree/84e399cefe2c366bcf717230eb15536f9f8df92e
Verified SHA-256: e0768ff1615d24c51ae6e9deaa4b486b972ab6a0548d58f64e9f9484fd693265
The cumulative theme-picker.patch remains based on pinned upstream
c121939acce8e4cd3b2c38708d4daa80bf5a1646 and reproduces the fork release tree.
Preferred: check out the exact fork commit above and build with
`cargo build --release --locked` (no additional patch).
Native configuration overlays are optional; keep existing config.kdl and
font-file untouched. Adaptive suggestion cache, counter toggle, SHM pool
replacement and congestion deadline repair are included. Prior release
paragraphs are historical. See docs/system/desktop/launchers.md for accepted
memory deviation, benchmark results, smoke evidence and rollback.

The fork README now distinguishes original upstream features and installers
from fork improvements and quiescent performance measurements. The new
main commit changes documentation only; the rebuilt release checksum is
unchanged. The release branch retains the original Stage 1.1 snapshot.

## Previous release: selection animation fix (2026-12-03)

Fork main: https://github.com/kmanisk/Foto/tree/ebb639e3e691d219389fa5db95c2696762891f34
Verified SHA-256: 5044bfb2ee03cb78090cf434dcb720e7c5fdcf0cb4739495ee978f2efc2190b5
Cumulative theme-picker.patch reproduces this tree from pinned upstream.
Alternatively build the exact fork commit without reapplying the patch.
Selection animation is compositor-paced and elapsed-time-based, with no
hardcoded refresh rate. See docs/system/desktop/launchers.md.

## Current local release: reusable selector pins (2026-12-09)

Published fork commit: 81a538757bcdeadc9b71965fdf2cd76a79ff9533 (main).
Verified executable SHA-256: e55e3d5348c9e357eb680e9a7a3c15ad6bbd9795db0358b1f5b44f05e864adf2.
The cumulative theme-picker.patch reproduces the deployed source from pinned
upstream. The published fork commit contains the exact tested Rust source;
its README-only addition does not alter the executable. Local checkout:
~/.local/state/foto-lab.nX6Dip/src; isolated development/verification:
~/.local/state/foto-pins-20261209/src.

The new opt-in selector API is --pin-namespace NAME --pin-id-nth N, for
non-sensitive dmenu catalogs with explicit stable IDs. Ctrl+P toggles the
highlighted row; pinned matching rows are stably ordered before unpinned
matches. Selection output, underlying indices, filtering and normal actions
are unchanged. Pins are bounded (512 IDs/namespace), stored atomically in
$XDG_STATE_HOME/foto/pins/NAME.json (default ~/.local/state/foto/pins).
No storage access in disabled selectors; no new crates, threads, timers or
services. Theme and emoji wrappers enable independent namespaces. Existing
clipboard pinning stays with its existing backend. Password, multi-select
and custom-key selector combinations are not supported by native pins.
Validation: 108 release tests passed, two existing ignored, strict Clippy;
16 isolated Wayland selection/action cases, five invalid CLI checks.
21-run interleaved first-frame medians, old/new-disabled/new-enabled:
themes 15.0/14.1/14.4 ms, emoji 22.6/22.6/23.1 ms.
Evidence and rollback: ~/.local/state/foto-pins-20261209/.
