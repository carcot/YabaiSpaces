from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent


class QuitShortcutTests(unittest.TestCase):
    def test_panel_consumes_command_q_without_dispatching_quit(self):
        source = (ROOT / "YabaiIndicator/YabaiAppDelegate.swift").read_text()
        panel = source[source.index("class KeyPanel:"):source.index("// Policy for cursor restoration")]
        harness = "import AppKit\n" + panel + '''
@MainActor final class Target: NSObject {
    var calls = 0
    @objc func quit(_ sender: Any?) { calls += 1 }
}
@main struct Checks {
    @MainActor static func main() {
        _ = NSApplication.shared
        NSApp.setActivationPolicy(.prohibited)
        let target = Target()
        let menu = NSMenu()
        let item = menu.addItem(withTitle: "Quit", action: #selector(Target.quit(_:)), keyEquivalent: "q")
        item.target = target
        let panel = KeyPanel(contentRect: .zero, styleMask: [.nonactivatingPanel],
                             backing: .buffered, defer: false)
        panel.menu = menu
        func event(_ flags: NSEvent.ModifierFlags, _ code: UInt16 = 12) -> NSEvent {
            NSEvent.keyEvent(with: .keyDown, location: .zero, modifierFlags: flags,
                            timestamp: 0, windowNumber: panel.windowNumber, context: nil,
                            characters: "q", charactersIgnoringModifiers: "q",
                            isARepeat: false, keyCode: code)!
        }
        for flags: NSEvent.ModifierFlags in [.command, [.command, .shift],
                                             [.command, .option], [.command, .capsLock]] {
            precondition(panel.performKeyEquivalent(with: event(flags)))
            precondition(target.calls == 0)
        }
        precondition(!panel.performKeyEquivalent(with: event([])))
        precondition(!panel.performKeyEquivalent(with: event(.control)))
        precondition(!panel.performKeyEquivalent(with: event(.command, 13)))
        // Explicit selection still invokes the menu action; no real app is quit.
        menu.performActionForItem(at: 0)
        precondition(target.calls == 1)
    }
}
'''
        with tempfile.TemporaryDirectory(prefix="ys-quit-") as directory:
            path = Path(directory)
            swift = path / "Checks.swift"
            swift.write_text(harness)
            executable = path / "checks"
            subprocess.run(["xcrun", "swiftc", "-parse-as-library", "-module-cache-path",
                            str(path / "cache"), str(swift), "-o", str(executable)], check=True)
            subprocess.run([str(executable)], check=True, timeout=20)

    def test_quit_menus_have_no_keyboard_shortcut(self):
        app = (ROOT / "YabaiIndicator/YabaiIndicatorApp.swift").read_text()
        self.assertIn("CommandGroup(replacing: .appTermination) { }", app)
        manager = (ROOT / "YabaiIndicator/Managers/PanelManager.swift").read_text()
        self.assertRegex(manager, r'title: "Quit",\s*action: #selector\(quit\),\s*keyEquivalent: ""')
        delegate = (ROOT / "YabaiIndicator/YabaiAppDelegate.swift").read_text()
        self.assertRegex(delegate, r'withTitle: "Quit",\s*action: #selector\(quit\),\s*keyEquivalent: ""')


if __name__ == "__main__":
    unittest.main()
