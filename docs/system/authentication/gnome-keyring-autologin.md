# GNOME Keyring and Passwordless TTY1 Autologin

## Context and Root Cause

The workstation uses passwordless autologin at TTY1 via systemd unit override:
`/etc/systemd/system/getty@tty1.service.d/override.conf`:

```ini
[Service]
ExecStart=
ExecStart=-/usr/bin/agetty --autologin onyx --noclear %I $TERM
```

When `agetty --autologin` authenticates the user, PAM (`/etc/pam.d/login`) executes without requesting a password (`PAM_AUTHTOK` is null).

The PAM module `pam_gnome_keyring.so`:
1. Requires the typed user password during the `auth` phase to decrypt `~/.local/share/keyrings/login.keyring`.
2. Under autologin, PAM logs: `gkr-pam: couldn't unlock the login keyring.`.
3. Consequently, `gnome-keyring-daemon` starts with the `login` collection in a locked state (`org.freedesktop.Secret.Collection.Locked: true`).

Whenever an application queried Secret Service over D-Bus (`org.freedesktop.secrets`):
- A graphical or background prompt was requested.
- In headless, CLI, subagent, or non-interactive terminal workflows (such as `git push` invoking `/usr/bin/gh auth git-credential`), no interactive PIN prompt could complete, causing the command to hang indefinitely on D-Bus `poll()` calls.

---

## Permanent Resolution

Two complementary layers permanently eliminate lockouts, hangs, and prompts:

### 1. GNOME Keyring Blank Master Password (Auto-Unlock at Boot)

Under passwordless autologin, GNOME Keyring supports automatic unlocking when the keyring password is set to empty/blank (`""`), as documented in official Arch Linux guidance:
- When `login.keyring` has a blank master password, `gnome-keyring-daemon` decrypts it immediately on startup at boot.
- The `Login` collection reports `Locked: 0` (`false`) from session start.
- Any desktop or CLI application requesting Secret Service receives credentials immediately without prompts or hangs.
- Utility: `~/.local/bin/keyring-set-blank-password` (source: `dot_local/bin/executable_keyring-set-blank-password`) uses D-Bus Secret Service `org.gnome.keyring.InternalUnsupportedGuiltRiddenInterface` (`ChangeWithMasterPassword`) to convert the keyring password to blank without deleting existing keys or exposing passwords to logs.

### 2. Direct GitHub CLI Credential Storage (Zero-D-Bus Immunity)

To guarantee that Git operations (`git push`, `git pull`, `git fetch`) never depend on or hang on desktop daemons or D-Bus:
- `~/.config/gh/hosts.yml` stores the GitHub OAuth token directly with permissions `0600`:
  ```yaml
  github.com:
      oauth_token: gho_...
      user: kmanisk
      git_protocol: https
  ```
- GitHub CLI (`gh` and `gh auth git-credential`) reads the token directly from `hosts.yml`.
- Secret Service queries are completely bypassed during git operations, executing credential resolution in under 10 ms.

---

## Security Model and Threat Analysis

Setting a blank master password on GNOME Keyring is an intentional architectural trade-off that aligns with the machine's existing passwordless autologin design.

### 1. The Fundamental Architectural Constraint

In Linux desktop security, it is mathematically impossible to have:
1. Zero password entered at boot (passwordless autologin), **and**
2. An encrypted keyring that automatically decrypts itself without an external secret source.

Because PAM receives no user password at login, `pam_gnome_keyring.so` has no encryption key. Attempting to maintain an encrypted keyring under autologin forces unwanted prompt dialogs on every session and breaks automated, background, and CLI operations. Setting a blank password is the canonical Arch Linux solution for autologin workstations.

### 2. Threat Vector Assessment

| Threat Vector | Security Impact | Rationale / Mitigations |
| :--- | :--- | :--- |
| **Physical Laptop Theft** | **No change in risk profile** | The workstation already boots directly into an active, unlocked desktop session (`agetty --autologin onyx`) with passwordless `sudo` execution. An unauthorized person with physical access to the machine already possesses full shell and filesystem control upon powering it on. |
| **Userland Process Isolation** | **Minimal delta** | Any malicious process running as user `onyx` can read the unlocked `login.keyring` over D-Bus or disk (`~/.local/share/keyrings/login.keyring`, mode `0600`). However, under standard Linux Discretionary Access Control (DAC), any process running as `onyx` already has complete read access to user files, browser cookies, shell history, and SSH keys. DAC permissions (`0700` directories, `0600` files) prevent other Unix user accounts from reading secrets. |
| **Master Passwords and Banking Secrets** | **Fully protected** | Sensitive personal credentials, banking logins, and master secrets are stored in **KeePassXC** (`~/Sync/KeePass/vault.kdbx`), not GNOME Keyring. The KeePassXC database is protected by an independent AES-256 master passphrase and is never decrypted automatically on boot. |

### 3. Application Credential Matrix

| Application | Credential Storage Mechanism | GNOME Keyring Dependent? | Prompt-Free at Boot? |
| :--- | :--- | :--- | :--- |
| **Concord (Discord TUI)** | `credentials.store = "plain"` (`~/.local/state/concord/`, `0600`) | No | Yes |
| **Brave Browser** | `--password-store=basic` + KeePassXC native messaging | No | Yes |
| **GitHub CLI (`gh`) / Git** | `~/.config/gh/hosts.yml` (`0600`) | No | Yes |
| **Antigravity CLI (`agy`)** | Composite token storage (`antigravity-oauth-token`, `0600`) | No | Yes |
| **FreeRDP / Remote Sessions** | GNOME Keyring (`login.keyring`, unencrypted) | Yes | Yes (auto-unlocked) |
| **KeePassXC Password Vault** | `~/Sync/KeePass/vault.kdbx` (AES-256, user-typed passphrase) | No | Encrypted at rest |

### 4. Optional Future Hardening: Full Disk Encryption (LUKS)

If physical theft protection is required in the future while retaining a prompt-free desktop session:
1. Deploy Full Disk Encryption (LUKS2) on the root partition.
2. The user enters a single passphrase at system boot to unlock the NVMe drive via the initramfs (`sd-encrypt`).
3. Once the drive is decrypted, TTY1 passwordless autologin into Sway proceeds automatically with zero desktop password prompts.
4. If the laptop is lost or stolen while powered off, all files, tokens, and keyrings remain cryptographically inaccessible.

---

## Verification

- `login.keyring` unlocked status: `python3 -c "import dbus; bus=dbus.SessionBus(); col=bus.get_object('org.freedesktop.secrets', '/org/freedesktop/secrets/collection/login'); print(col.Get('org.freedesktop.Secret.Collection', 'Locked', dbus_interface='org.freedesktop.DBus.Properties'))"` returns `0` (`False`).
- Manual lock/unlock roundtrip: locked with `Lock()`, then unlocked cleanly with empty password struct via `UnlockWithMasterPassword`.
- GitHub CLI status: `gh auth status` returns `✓ Logged in to github.com account kmanisk (/home/onyx/.config/gh/hosts.yml)`.
- Git credential resolution: `printf "protocol=https\nhost=github.com\n\n" | /usr/bin/gh auth git-credential get` returned username and token instantly.
- Secret Service D-Bus operations: verified using `secret-tool store`, `lookup`, and `clear` with zero prompts and sub-20ms latency.
- Live Git push: `git push origin master` in `~/.local/share/chezmoi` completed without delays or prompts.
