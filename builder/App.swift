import SwiftUI
import AppKit

func runner(_ args: [String]) -> Process {
    let p = Process()
    let root = Bundle.main.resourceURL!
    p.executableURL = URL(fileURLWithPath: "/usr/bin/env")
    p.arguments = ["python3", "-B", "-u", root.appendingPathComponent("builder/mac.py").path] + args
    var env = ProcessInfo.processInfo.environment
    env["PATH"] = ["/opt/homebrew/bin", "/usr/local/bin", "/Applications/CMake.app/Contents/bin", env["PATH"] ?? "", "/usr/bin:/bin:/usr/sbin:/sbin"].filter { !$0.isEmpty }.joined(separator: ":")
    env["PYTHONNOUSERSITE"] = nil
    p.environment = env
    p.currentDirectoryURL = root
    return p
}

final class Session: ObservableObject {
    @Published var input: URL?
    @Published var output = FileManager.default.urls(for: .downloadsDirectory, in: .userDomainMask)[0]
    @Published var light = false
    @Published var busy = false
    @Published var phase = "Choose your US Wii U game to begin."
    @Published var log = ""
    @Published var result: URL?
    @Published var progress: Double?
    var process: Process?
    func choose(_ game: Bool) {
        let panel = NSOpenPanel()
        panel.canChooseFiles = game
        panel.canChooseDirectories = true
        panel.canCreateDirectories = !game
        panel.prompt = game ? "Use game" : "Save here"
        if panel.runModal() == .OK, let url = panel.url {
            if game { input = url } else { output = url }
            result = nil
            phase = "Ready to build."
        }
    }
    func line(_ s: String) {
        if s.hasPrefix("OUTPUT=") { result = URL(fileURLWithPath: String(s.dropFirst(7))); return }
        if s.contains("extracting disc") { phase = "Extracting disc…" }
        if s.contains("== recompiling") { phase = "Recompiling your game…" }
        if s.contains("== building") { phase = "Preparing iOS build…" }
        if s.first == "[", let percent = s.firstIndex(of: "%"), let n = Double(s[..<percent].dropFirst().trimmingCharacters(in: .whitespaces)) {
            phase = n >= 100 ? "Packaging IPA…" : "Compiling for iPhone · \(Int(n))%"
            progress = n >= 100 ? nil : n / 100
        }
        if s.contains("Verifying IPA") { phase = s }
        log = String((log + s + "\n").suffix(14000))
    }
    func build() {
        guard let input, !busy else { return }
        let p = runner([input.path, output.path, light ? "light" : "full"])
        let pipe = Pipe()
        p.standardOutput = pipe
        p.standardError = pipe
        result = nil
        progress = nil
        log = ""
        phase = "Checking tools and fetching source…"
        do { try p.run() } catch { phase = error.localizedDescription; return }
        busy = true
        process = p
        Task { @MainActor in
            do {
                for try await text in pipe.fileHandleForReading.bytes.lines { line(text) }
            } catch { line(error.localizedDescription) }
            p.waitUntilExit()
            busy = false
            process = nil
            phase = p.terminationStatus == 0 && result != nil ? "IPA verified. Sign it with your sideloading tool." : String(log.split(separator: "\n").last ?? "Build interrupted.")
        }
    }
}

@main struct Builder: App {
    @StateObject private var model = Session()
    @State private var details = false
    init() {
        let a = CommandLine.arguments
        if a.count == 5 && a[1] == "--build" {
            let p = runner(Array(a.dropFirst(2)))
            do { try p.run(); p.waitUntilExit(); exit(p.terminationStatus) }
            catch { print(error); exit(1) }
        }
    }
    var body: some Scene {
        Window("Wind Waker HD Builder", id: "main") {
            VStack(alignment: .leading, spacing: 18) {
                HStack(spacing: 16) {
                    Image(nsImage: NSApp.applicationIconImage).resizable().frame(width: 72, height: 72)
                    VStack(alignment: .leading, spacing: 5) {
                        Text("Wind Waker HD").font(.system(size: 28, weight: .bold, design: .rounded))
                        Text("DUO   /   PERSONAL IPA BUILDER").font(.caption.bold()).tracking(1.6).foregroundStyle(.cyan)
                    }
                }
                GroupBox {
                    VStack(alignment: .leading, spacing: 14) {
                        row("Game", model.input?.path ?? "Extracted folder, WUD or WUX", true)
                        Divider()
                        row("Save to", model.output.path, false)
                        Divider()
                        Toggle("Lightweight IPA", isOn: $model.light)
                        Text(model.light ? "Copy the game folder to Documents/game after signing." : "Include the game files for a self-contained installation.").foregroundStyle(.secondary)
                    }.padding(10)
                }.disabled(model.busy)
                HStack {
                    if model.busy {
                        if let progress = model.progress { ProgressView(value: progress).frame(width: 96) }
                        else { ProgressView().controlSize(.small) }
                    }
                    Text(model.phase).lineLimit(3).textSelection(.enabled)
                    Spacer()
                    if model.busy { Button("Cancel") { model.process?.terminate() } }
                    else {
                        if let url = model.result { Button("Reveal") { NSWorkspace.shared.activateFileViewerSelecting([url]) } }
                        Button("Build IPA") { model.build() }.keyboardShortcut(.defaultAction).disabled(model.input == nil).controlSize(.large)
                    }
                }
                DisclosureGroup("Build log", isExpanded: $details) {
                    ScrollView { Text(model.log).font(.system(.caption, design: .monospaced)).textSelection(.enabled).frame(maxWidth: .infinity, alignment: .leading) }.frame(height: 145)
                }
                Text("Downloads pinned source from GitHub. Your game stays on this Mac. Keep the IPA and log private.").font(.callout).foregroundStyle(.secondary)
            }.padding(26).frame(width: 590).background(LinearGradient(colors: [Color(red: 0.05, green: 0.19, blue: 0.32), Color(red: 0.05, green: 0.08, blue: 0.14)], startPoint: .topLeading, endPoint: .bottomTrailing)).preferredColorScheme(.dark)
        }.windowResizability(.contentSize)
    }
    func row(_ name: String, _ path: String, _ game: Bool) -> some View {
        HStack {
            Text(name).bold().frame(width: 62, alignment: .leading)
            Text(path).lineLimit(1).truncationMode(.middle).help(path)
            Spacer()
            Button("Choose…") { model.choose(game) }
        }
    }
}
