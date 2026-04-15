# Anti-Forensic Concepts Lab - Educational Demonstration

This repository contains a GUI-based digital forensics and incident response (DFIR) lab that demonstrates common anti-forensic ideas in a safe, educational format.

## Goal

The main script, `demonstration.py`, is designed to help learners understand how anti-forensic behavior can be identified through investigative methodology, artifact comparison, and cross-source correlation.

## Methodology Used

The demonstration follows a practical forensic workflow:

1. Collect evidence from multiple native sources.
2. Compare expected vs observed artifacts.
3. Identify inconsistencies, gaps, and suspicious absences.
4. Correlate independent artifacts to increase confidence.
5. Produce an interpretation that mirrors real triage logic.

The GUI organizes this into focused tabs so each concept can be tested independently and interpreted in context.

## Techniques Demonstrated

### 1) Log Gap Analysis
- Pulls recent Windows Security log entries.
- Looks for timeline discontinuities and suspicious gaps.
- Reinforces that missing logs can be evidence of tampering.

### 2) Timestamp Inconsistency
- Creates, edits, and copies files while capturing metadata changes.
- Compares creation and modification behavior.
- Demonstrates how timestamp anomalies can indicate manipulation.

### 3) Base64 Obfuscation
- Encodes and decodes command strings.
- Shows PowerShell `-EncodedCommand` execution format.
- Explains why base64 is obfuscation, not encryption.

### 4) LOLBins (Living Off The Land Binaries)
- Runs legitimate utilities such as `certutil`, `wmic`, and PowerShell.
- Shows how trusted binaries can be dual-use.
- Highlights argument- and parent-process-based detection.

### 5) Memory vs Disk Artifact View
- Compares active process visibility and on-disk executable presence.
- Explains in-memory execution concepts.
- Emphasizes surviving artifacts like prefetch, AmCache, and NTFS records.

### 6) Steganography (LSB)
- Creates a carrier image and embeds a hidden string in LSBs.
- Verifies extraction to prove payload persistence.
- Discusses statistical and tooling-based detection approaches.

### 7) Process Tree Analysis
- Builds parent/child process relationships.
- Flags suspicious execution chains.
- Demonstrates why ancestry often reveals attacker behavior.

### 8) Artifact Reduction
- Compares installed software footprint vs portable execution footprint.
- Examines uninstall keys, startup keys, and software hive traces.
- Teaches that reduced footprint does not mean no evidence.

### 9) Cross-Artifact Correlation
- Queries recent files, prefetch, RunMRU, and event logs.
- Shows that independent corroboration greatly increases evidentiary strength.

### 10) Too-Clean System Analysis
- Scores system "normal noise" across multiple artifact categories.
- Treats unusual absence of expected traces as an indicator.
- Demonstrates anti-forensic detection through negative evidence.

## Requirements

- OS: Windows (the demo uses Windows-specific commands and registry paths).
- Python: 3.9+ recommended.
- Built-in modules: `tkinter`, `subprocess`, `base64`, `os`, `time`, `shutil`, `datetime`, `pathlib`.
- External package required:
  - `psutil`
- Optional package (enables full steganography tab behavior):
  - `Pillow`

## Setup

From the project folder, install dependencies:

```powershell
pip install psutil pillow
```

If `pip` maps to a different Python installation on your machine, use:

```powershell
py -m pip install psutil pillow
```

## How to Run `demonstration.py`

In PowerShell:

```powershell
cd "d:\Projects\Talks\null-community-gurugram-april-18"
py demonstration.py
```

Alternative command:

```powershell
python demonstration.py
```

A Tkinter desktop window opens with 10 tabs. Use each tab's run button to execute and inspect outputs.

## Notes

- Some tabs call commands that may require elevated permissions or specific Windows logging configuration.
- Output can vary by host configuration, audit policy, and local system activity.
- This project is for defensive education and forensic understanding.
