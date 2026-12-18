from pathlib import Path
import hashlib, re

SUSPICIOUS_IMPORTS = {"VirtualAlloc", "WriteProcessMemory", "CreateRemoteThread",
                     "SetWindowsHookEx", "WinExec", "ShellExecute"}
def inspect_file(path: str) -> dict:
    p = Path(path)
    data = p.read_bytes()
    findings = []
    if data[:2] == b"MZ":
        findings.append("Windows PE/DOS header detected.")
    else:
        findings.append("No MZ header: file may not be a Windows PE executable.")
    if b"UPX!" in data:
        findings.append("UPX marker found; packed content may limit static inspection.")
    strings = [x.decode("ascii", "ignore") for x in re.findall(rb"[ -~]{5,}", data)]
    hits = sorted({name for name in SUSPICIOUS_IMPORTS if any(name.lower() in s.lower() for s in strings)})
    if hits:
        findings.append("Review these API-name strings in context: " + ", ".join(hits))
    findings.append(f"File size: {len(data):,} bytes")
    findings.append(f"SHA-256: {hashlib.sha256(data).hexdigest()}")
    findings.append("Static heuristics are indicators only; they do not prove malicious behaviour.")
    return {"findings": findings, "strings_count": len(strings)}
