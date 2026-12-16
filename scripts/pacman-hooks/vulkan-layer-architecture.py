#!/usr/bin/python3
"""Correct architecture metadata for the installed LSFG and vkBasalt manifests."""
import json
import os
from pathlib import Path
import stat
import sys
import tempfile

DIRECTORY = Path('/usr/share/vulkan/implicit_layer.d')
TARGETS = {
    'VkLayer_LSFGVK_frame_generation.json': ('VK_LAYER_LSFGVK_frame_generation', 'liblsfg-vk-layer.so', '64'),
    'VkLayer_LSFGVK_frame_generation.x86.json': ('VK_LAYER_LSFGVK_frame_generation_x86', 'liblsfg-vk-layer.x86.so', '32'),
    'vkBasalt.json': ('VK_LAYER_VKBASALT_post_processing', 'libvkbasalt.so', '64'),
    'vkBasalt.x86.json': ('VK_LAYER_VKBASALT_post_processing', 'libvkbasalt.so', '32'),
}
SUPPORTED = {'1.0.0', '1.0.1', '1.1.0', '1.1.1', '1.1.2', '1.2.0'}


def corrected(data, target):
    name, library, arch = target
    layer = data['layer']
    if (layer['name'], layer['library_path']) != (name, library):
        raise ValueError('unexpected layer name or library path')
    version = data['file_format_version']
    if version not in SUPPORTED:
        raise ValueError(f'unreviewed manifest format {version!r}')
    if 'library_arch' in layer and layer['library_arch'] != arch:
        raise ValueError('upstream architecture differs; review required')
    if version == '1.2.0' and layer.get('library_arch') == arch:
        return False
    data['file_format_version'] = '1.2.0'
    layer['library_arch'] = arch
    return True


def repair(directory):
    failed = False
    for filename, target in TARGETS.items():
        path = directory / filename
        try:
            st = path.lstat()
            if not stat.S_ISREG(st.st_mode) or st.st_uid != os.geteuid():
                raise ValueError('not a regular file owned by the executing user')
            data = json.loads(path.read_text())
            if not corrected(data, target):
                continue
            with tempfile.NamedTemporaryFile(mode='w', dir=directory, prefix='.layer-arch-', delete=False) as stream:
                temporary = Path(stream.name)
                try:
                    os.fchmod(stream.fileno(), stat.S_IMODE(st.st_mode))
                    os.fchown(stream.fileno(), st.st_uid, st.st_gid)
                    json.dump(data, stream, indent=2)
                    stream.write('\n')
                    stream.flush()
                    os.fsync(stream.fileno())
                    os.replace(temporary, path)
                finally:
                    temporary.unlink(missing_ok=True)
            print(f'Corrected {filename}: {target[2]}-bit')
        except FileNotFoundError:
            # Optional package not installed.
            continue
        except (OSError, ValueError, KeyError, TypeError) as exc:
            failed = True
            print(f'{filename}: {exc}; preserved original', file=sys.stderr)
    return int(failed)


if __name__ == '__main__':
    if os.geteuid() != 0:
        sys.exit('Run as root for system Vulkan manifests')
    sys.exit(repair(DIRECTORY))
