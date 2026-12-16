"""Resolve only original theme-owned wallpaper collections."""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

THEME_CACHE = Path(os.path.expanduser("~/.cache/theme/themes"))


def normalized_slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-")


def compact_name(value: str, *, donor: bool = False) -> str:
    value = str(value).lower().replace("_", "-")
    if donor:
        value = re.sub(r"^omarchy[- ]?", "", value)
    return re.sub(r"[^a-z0-9]+", "", value)


def repository_wallpapers_are_authoritative(theme: dict) -> bool:
    source = theme.get("source") or {}
    repository = str(source.get("repository") or "")
    provider = str(source.get("provider") or "").casefold()
    return (
        repository.startswith(("https://github.com/", "https://www.github.com/"))
        and (provider == "omarchy" or bool(source.get("official_builtin")))
    )


# Distinctive authored collections: neither receive nor donate shared art.
# Names and standalone repository identities are both protected.
EXCLUSIVE_WALLPAPER_OWNERS = {
    'batman': 'https://github.com/oldjobobo/omarchy-batman-theme',
    'batou': 'https://github.com/hancore-linux/omarchy-batou-theme',
    'bauhaus': 'https://github.com/somerocketeer/omarchy-bauhaus-theme',
    'berserk-1997': 'https://github.com/gustavohariel/omarchy-berserk-1997-theme',
    'black-mesa': 'https://github.com/shiver-dev01/omarchy-black-mesa-theme',
    'blade-rainner': 'https://github.com/yumhum/omarchy-blade-rainner-theme',
    'cathedral-of-static': 'https://github.com/leaflessbranch/omarchy-cathedral-of-static-theme',
    'circuit-horizon': 'https://github.com/jennabrinning/omarchy-circuit-horizon-theme',
    'eva-01': 'https://github.com/ql1max/omarchy-eva-01',
    'greek-noir': 'https://github.com/hancore-linux/omarchy-greek-noir-theme',
    'luna-xp': 'https://github.com/kyryl-bogach/omarchy-luna-xp-theme',
    'matrix': 'https://github.com/bvisagie/omarchy-matrix-theme',
    'omatrix': 'https://github.com/0x1ocean/omarchy-omatrix-theme',
    'terminator': 'https://github.com/benwillems/omarchy-terminator-theme',
    'the-impossible-hotel': 'https://github.com/leaflessbranch/omarchy-the-impossible-hotel-theme',
    'the-matrix': 'https://github.com/cerealthriller/omarchy-the-matrix-theme',
    'unit-eva-001': 'https://github.com/mmilei/omarchy-unit-eva-001-theme',
    'van-gogh': 'https://github.com/nirmal314/omarchy-van-gogh-theme',
    'vault': 'https://github.com/r-bart/omarchy-vault-theme',
    'venice-from-above': 'https://github.com/mattbbia/venice-from-above',
    'windows-dark-mode': 'https://github.com/oldjobobo/omarchy-windows-dark-mode-theme',
    'winslow': 'https://github.com/chipkoziara/omarchy-winslow-theme',
    'xenobotany-lab-no-7': 'https://github.com/leaflessbranch/omarchy-xenobotany-lab-no-7-theme',
}
# Change this token whenever the ownership rules change. Old indexes fail
# closed until the ordinary offline maintenance rebuilds them.
EXCLUSIVE_POLICY_TOKEN = "exclusive-collections-v1"  # gitleaks:allow (public cache schema version)


def _exclusive_wallpaper_owner(theme_name: str, theme: dict) -> str | None:
    repository = str((theme.get("source") or {}).get("repository") or "").casefold().rstrip("/")
    repository = repository.removesuffix(".git").replace("https://www.github.com/", "https://github.com/")
    key = compact_name(theme_name, donor=True)
    for owner, source in EXCLUSIVE_WALLPAPER_OWNERS.items():
        if key == compact_name(owner, donor=True) or repository == source:
            return owner
    return None


def _wallpaper_candidates(theme: dict) -> list[str]:
    values = (theme.get("assets") or {}).get("wallpapers") or []
    if isinstance(values, str):
        values = [values]
    return [str(value) for value in values if str(value).strip()]


def _has_wallpapers(theme: dict) -> bool:
    return bool(_wallpaper_candidates(theme))


def wallpaper_candidate_scopes(theme: dict) -> tuple[str, ...]:
    """Return canonical repository wallpaper roots declared by a theme.

    Standalone repositories usually yield ``backgrounds/``. Official Omarchy
    built-ins live inside the shared omacom/omarchy repository and yield roots
    such as ``themes/everforest/backgrounds/``. These roots are authoritative
    for repository discovery/cycling so sibling themes can never leak in.
    """
    conventional = {"background", "backgrounds", "wallpaper", "wallpapers", "bg"}
    scopes: set[str] = set()
    for value in _wallpaper_candidates(theme):
        normalized = str(value).replace("\\", "/").lstrip("./")
        parts = [part for part in normalized.split("/") if part]
        for index, part in enumerate(parts[:-1]):
            if part.casefold() in conventional:
                scopes.add("/".join(parts[: index + 1]) + "/")
                break
    return tuple(sorted(scopes))


def wallpaper_path_allowed(theme: dict, path: str) -> bool:
    """Whether a repository path belongs to this theme's canonical wallpaper roots."""
    scopes = wallpaper_candidate_scopes(theme)
    if not scopes:
        return True
    normalized = str(path).replace("\\", "/").lstrip("./")
    return any(normalized.startswith(scope) for scope in scopes)


def load_theme(theme_name: str, cache_dir: Path = THEME_CACHE) -> dict | None:
    path = cache_dir / f"{theme_name}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, TypeError):
        return None
    return data if isinstance(data, dict) else None


def resolve_omarchy_wallpaper_source_info(
    theme_name: str,
    theme: dict,
    cache_dir: Path = THEME_CACHE,
) -> dict:
    """Return only the selected theme\u0027s original repository metadata."""
    # Locally curated palette-only themes opt out of wallpaper matching and
    # lazy downloads. The runtime applies their own BASE00 as a solid Sway bg.
    # Preserve existing themes' own/alias/identity/semantic donor policies.
    if (theme.get("assets") or {}).get("background_mode") == "solid":
        return {
            "kind": "none", "source_name": None, "source_theme": None,
            "style": None, "score": None,
        }
    owner = _exclusive_wallpaper_owner(theme_name, theme)
    if repository_wallpapers_are_authoritative(theme) and _has_wallpapers(theme) and (not owner or theme_name == owner):
        return {
            "kind": "own",
            "source_name": theme_name,
            "source_theme": theme,
            "style": None,
            "score": 0.0,
        }

    # Own artwork only. Do not fall back to aliases, identity, semantic
    # donors or a color-matched pool, including for old preferences files.
    return {
        "kind": "none", "source_name": None, "source_theme": None,
        "style": "own_only", "score": None,
    }


def resolve_omarchy_wallpaper_source(
    theme_name: str,
    theme: dict,
    cache_dir: Path = THEME_CACHE,
) -> tuple[str, dict] | None:
    info = resolve_omarchy_wallpaper_source_info(theme_name, theme, cache_dir)
    source_name = info.get("source_name")
    source_theme = info.get("source_theme")
    if not source_name or not isinstance(source_theme, dict):
        return None
    return str(source_name), source_theme
