import Foundation
import RealityKit
import Darwin

func fail(_ why: String) -> Never {
    FileHandle.standardError.write(Data((why + "\n").utf8))
    exit(1)
}
let args = Array(CommandLine.arguments.dropFirst())
guard PhotogrammetrySession.isSupported else { fail("Object Capture is unavailable on this Mac.") }
if args == ["--check"] { print("Apple Object Capture supported"); exit(0) }
guard args.count == 2 else { fail("Usage: capture photos-directory new-model.usdz") }
let input = URL(fileURLWithPath:args[0], isDirectory:true).standardizedFileURL.resolvingSymlinksInPath()
let target = URL(fileURLWithPath:args[1]).standardizedFileURL
let fm = FileManager.default
guard target.pathExtension.lowercased() == "usdz", !fm.fileExists(atPath:target.path),
    (try? fm.destinationOfSymbolicLink(atPath:target.path)) == nil else { fail("Choose a fresh .usdz output file.") }
guard let names = try? fm.contentsOfDirectory(at:input, includingPropertiesForKeys:[.isRegularFileKey,.isSymbolicLinkKey],options:.skipsHiddenFiles),
    names.count >= 3,
    names.allSatisfy({file in
        let info = try? file.resourceValues(forKeys:[.isRegularFileKey,.isSymbolicLinkKey])
        return info?.isRegularFile == true && info?.isSymbolicLink == false && ["jpg","jpeg","heic","png","tif","tiff"].contains(file.pathExtension.lowercased())
    }) else { fail("Use a dedicated folder with only the selected overlapping source photos.") }
guard target.deletingLastPathComponent().resolvingSymlinksInPath().path != input.path else { fail("Write outside the photo set.") }
do {
    let session = try PhotogrammetrySession(input:input)
    try session.process(requests:[.modelFile(url:target,detail:.reduced)])
    var produced = false
    for try await step in session.outputs {
        switch step {
        case .requestComplete(_, .modelFile(let file)): produced = fm.fileExists(atPath:file.path)
        case .requestError(_, let error): fail(error.localizedDescription)
        case .processingCancelled: fail("Reconstruction cancelled.")
        case .processingComplete:
            guard produced && fm.fileExists(atPath:target.path) else {fail("No model was produced. Check overlap and coverage.")}
            print(target.path)
            exit(0)
        default: break
        }
    }
    fail("Reconstruction ended before completion.")
} catch { fail(error.localizedDescription) }
