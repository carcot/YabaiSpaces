# YabaiSpaces 1.14.0

Prevents unintended keyboard-triggered quits while using the Spaces panel. Explicit clickable Quit actions remain available.

## Changes since 1.13.0

- Remove SwiftUI's default Quit keyboard shortcut and the panel context menu's Command-Q binding.
- Consume Command-Q in the keyboard-focused Spaces panel, including additional modifiers, before normal shortcut dispatch.
- Add an AppKit regression using the production panel class and guards against restoring the removed Quit bindings.
- Retain existing navigation, focus history, thumbnails, capture-memory fixes and shared screenshot service. No skhd configuration or macOS permission change is bundled.

The investigated exits followed AppKit's keyboard-equivalent/action/termination sequence. The logs did not record the exact keys; this release protects the source-supported Command-Q route without claiming every possible exit cause is eliminated.

## Download and verify

Assets: `YabaiSpaces-1.14.0-Universal.dmg` and `YabaiSpaces-1.14.0-Universal.dmg.sha256`. The DMG contains **YabaiSpaces.app** and an Applications shortcut. Download both files into the same directory:

```sh
shasum -a 256 -c YabaiSpaces-1.14.0-Universal.dmg.sha256
```

SHA-256: `a3b45334e29869ea86bfe560991da1ee7f36f3c4c07bcc4470be18b94294686a`. DMG size: **2,441,042 bytes**.

**Distribution warning:** Apple Development signed, **not Developer ID signed/notarized**. Local launch and signature checks do not establish Gatekeeper acceptance on another Mac. Follow the [installation guide](https://github.com/carcot/YabaiSpaces/blob/v1.14.0/docs/INSTALLATION.md); do not disable Gatekeeper or SIP to install YS.

## Verification and limits

All **58 tests passed with no skips in 106.918 seconds**, including the production-panel AppKit key-equivalent regression and existing actual-pixel freshness/panel exclusion, capture-before-focus, ownership/failure and both capture-memory checks. The input harness verifies consumption of Command-Q variants, ordinary input passing through, and explicit menu action dispatch. No Command-Q was injected into the user's applications.

The explicit clean signed universal Release build contains arm64/x86_64 slices. Its app was safely installed with a verified backup and matching designated requirement, then started with healthy native diagnostics and two actual panel cycles. The DMG packages that exact installed build. Mounted image contents, version/identity, strict Apple-anchored signature, architectures and Applications link match the verified build. Publication results are recorded in [SESSION_LOG.md](https://github.com/carcot/YabaiSpaces/blob/main/SESSION_LOG.md).

Intel runtime, every physical shortcut/click, multi-display/fullscreen cases, another actual sleep/wake cycle and multi-day memory behavior are not established by these checks. Existing asset, unreachable-catch and AppIntents warnings remain unrelated. Restarting resets screenshot caches/history; external Space switches still lack YS's pre-departure capture hook.

Preserve the working app/configuration, quit YS, replace into a clean `/Applications/YabaiSpaces.app` destination, then launch and verify. Installation does not install/repair skhd or grant macOS permissions.
