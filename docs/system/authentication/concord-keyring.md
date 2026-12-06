# Concord TUI: prompt-free startup under passwordless TTY autologin

## Cause

TTY1 uses `agetty --autologin onyx` and therefore supplies no password to
PAM. GNOME's encrypted `~/.local/share/keyrings/login.keyring` stays locked
after boot. Concord 2.7.1 originally used `credentials.store = "auto"`,
which selects GNOME Secret Service when available, even if the login
collection is locked. This triggered a GNOME unlock dialog, and cancellation
interrupted Concord's login.

A previous agent-added `~/.local/bin/concord` Python preflight **made the
prompt mandatory on every locked-keyring session**. It did not fix autologin
and was removed. The original installed binary `/usr/bin/concord` is again
the command resolved by Fish and Sway.

## Current implementation (2026-11-21)

`~/.config/concord/config.toml`, owned by
`dot_config/concord/config.toml` in chezmoi, explicitly sets:

```toml
[credentials]
store = "plain"
```

This is a supported Concord 2.7.1 backend. The application's credentials
no longer depend on GNOME Keyring and should not raise a Secret Service
unlock dialog when opening Concord. No wrapper, daemon, autostart hook, or
Sway reload is needed; existing `Ctrl+I` Fish and `Super+Alt+C` Sway
bindings continue invoking `concord` normally.

**Security tradeoff:** Concord's saved Discord session token is
**unencrypted on disk**. Its state directory is
`~/.local/state/concord` (verified `0700`), and Concord's own Unix
credential file uses `0600`. These permissions restrict other Unix
accounts, but do not defend against a process already running as this
user. Never upload, print, back up to an untrusted destination, or commit
the state directory. The existing encrypted GNOME login keyring was
**not deleted or made passwordless**; other apps may still use it.

Because the previous Discord token might live **only inside the locked
encrypted keyring**, a one-time Discord login (preferably QR code) may
be required to populate Concord's local credential file. No token was
extracted or migrated. After that, the app's supported plain backend
should restore the saved session without GNOME Keyring prompts.

This fixes **Concord's** prompt source, not every possible desktop app
that might use Secret Service. A system-wide promise of both passwordless
autologin and automatic decryption of a password-protected GNOME Keyring
is impossible without another unlocking mechanism or reducing secret
protection. Changing the PAM login flow or disabling GNOME Keyring
globally would require a separate, focused review.

## Verification and rollback

- Source/live Concord config files match, and the `plain` setting is
  documented in the installed Concord README.
- The previous Python wrapper was removed from `~/.local/bin` and
  chezmoi; Fish resolves `/usr/sbin/concord` (the packaged executable).
- The state directory remains `0700`; encrypted `login.keyring`
  remains mode `0600` and was not read.
- Live fresh login and persistence after reboot still need user
  verification; do not claim account authentication based on a config
  check alone.

To return to the encrypted-keyring backend, change
`credentials.store` to `"keychain"` in chezmoi and live config and
sign in via a password-authenticated PAM login or unlock the keyring
manually. This restores the keyring prompt under passwordless autologin
unless an alternative trusted unlock mechanism is implemented.