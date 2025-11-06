# 🔮 Coherence Vault Law-Sorter v1

An intelligent file organization system that automatically sorts, deduplicates, and categorizes files containing references to Laws 1-10.

## 📋 Overview

The Law-Sorter processes hundreds of Markdown or text files (chat logs, notes, etc.) and automatically organizes them into structured folders based on Law references detected in the content.

## ✨ Features

### Phase 1: Intelligent Sorting
- **Pattern Detection**: Uses regex to find "Law 1" through "Law 10" references
- **Flexible Matching**: Handles variations like "Law 1", "Law No. 5", "law #3", etc.
- **Multi-Law Files**: Copies files to multiple folders if they reference multiple laws
- **Special Categories**: Automatically detects Intro/Outro content
- **Smart Fallback**: Uncategorized folder for files without law references

### Phase 2: Deduplication & Reporting
- **SHA-256 Hashing**: Identifies duplicate files by content
- **Automatic Cleanup**: Keeps first occurrence, removes duplicates
- **Comprehensive Reports**:
  - `Duplicates_Report.txt` - List of all duplicates found
  - `Sorting_Summary.md` - Detailed breakdown of sorting results

### Phase 3: Story Correlation (Optional)
- **Story Detection**: Finds files with story/discussion/chat keywords
- **Law Association**: Links stories to specific laws
- **Organized Subfolders**: Creates `Law_X/Stories/` for narrative content

## 🚀 Quick Start

### 1. Setup Your Files

Create a folder called `Master_Equation_Raw` and place all your files there:

```bash
mkdir Master_Equation_Raw
# Copy your files into Master_Equation_Raw/
```

### 2. Run the Sorter

Basic usage:
```bash
python law_sorter.py
```

With custom directories:
```bash
python law_sorter.py --source MyFiles --dest OrganizedFiles
```

With story correlation enabled:
```bash
python law_sorter.py --enable-stories
```

### 3. Review Results

Check the `Cleaned_Laws/` folder for organized files and reports.

## 📁 Output Structure

After running, you'll get:

```
Cleaned_Laws/
├── Intro/                    # Introduction files
├── Law_1/                    # Files referencing Law 1
│   └── Stories/              # (Optional) Story files about Law 1
├── Law_2/                    # Files referencing Law 2
│   └── Stories/
├── ...
├── Law_10/                   # Files referencing Law 10
│   └── Stories/
├── Outro/                    # Summary/Conclusion files
├── Uncategorized/            # Files with no law references
├── Duplicates_Report.txt     # List of removed duplicates
└── Sorting_Summary.md        # Comprehensive sorting report
```

## 🔍 Detection Patterns

### Law References
The sorter detects these patterns (case-insensitive):
- `Law 1`, `Law 01`, `Law 10`
- `Law No. 5`, `Law No.3`
- `Law #7`, `law # 2`

### Special Content
- **Intro**: Files containing "Introduction to the Laws"
- **Outro**: Files with "Summary", "Conclusion", or "Outro"
- **Stories**: Files with "story", "discussion", or "chat" keywords

## 📊 Example Output

```
============================================================
🔮 COHERENCE VAULT LAW-SORTER V1
============================================================

📁 Creating folder structure in Cleaned_Laws/
   ✓ Created Law_1/
   ✓ Created Law_2/
   ...
   ✓ Created Uncategorized/

============================================================
PHASE 1: Sorting Files by Law References
============================================================
📊 Found 247 files to process

[1/247] Processing: conversation_law1.md
   ✓ Copied to: Law_1
[2/247] Processing: laws_overview.md
   📌 Multiple laws detected: Law_1, Law_2, Law_3
   ✓ Copied to: Law_1, Law_2, Law_3
...

✅ Phase 1 complete: 247 files processed

============================================================
PHASE 2: Generating Reports
============================================================
✓ Created Duplicates_Report.txt
✓ Created Sorting_Summary.md

============================================================
✨ ALL PHASES COMPLETE
============================================================

📊 Summary:
   • Files processed: 247
   • Unique files: 198
   • Duplicates removed: 49
   • Multi-law files: 12
   • Uncategorized files: 8

📁 Results saved to: Cleaned_Laws/
   • See Sorting_Summary.md for detailed breakdown
   • See Duplicates_Report.txt for duplicate info
```

## 🛠️ Command-Line Options

```
usage: law_sorter.py [-h] [--source SOURCE] [--dest DEST] [--enable-stories]

options:
  -h, --help         Show this help message
  --source SOURCE    Source directory (default: Master_Equation_Raw)
  --dest DEST        Destination directory (default: Cleaned_Laws)
  --enable-stories   Enable Phase 3: Story correlation
```

## 📝 Notes

### File Handling
- **Preserves Originals**: Source files are copied, not moved
- **Name Collisions**: Automatically renames duplicates (e.g., `file_1.md`, `file_2.md`)
- **Text Integrity**: Reads with error handling, preserves metadata

### Multi-Law Files
Files referencing multiple laws are copied to each relevant folder:
- Original: `all_laws_explained.md`
- Copied to: `Law_1/`, `Law_2/`, `Law_3/`, etc.

### Deduplication
- Uses SHA-256 content hashing
- Binary-level comparison (ignores filename)
- Keeps first encountered version
- All duplicates logged in report

## 🔧 Customization

The script is designed to be easily customizable. Key areas:

### Pattern Matching (line 24-28)
```python
self.law_pattern = re.compile(r"\b[Ll]aw\s*(?:No\.?|#)?\s*(\d{1,2})\b")
self.intro_pattern = re.compile(r"\b[Ii]ntroduction\s+to\s+the\s+[Ll]aws\b")
self.outro_pattern = re.compile(r"\b([Ss]ummary|[Cc]onclusion|[Oo]utro)\b")
```

### Law Range (line 18)
```python
self.law_folders = [f"Law_{i}" for i in range(1, 11)]  # Currently 1-10
```

### Folder Names (line 19)
```python
self.special_folders = ["Intro", "Outro", "Uncategorized"]
```

## 🐛 Troubleshooting

### "Source directory does not exist"
Create the `Master_Equation_Raw` folder:
```bash
mkdir Master_Equation_Raw
```

### Files not being categorized
- Check that files contain recognizable Law patterns
- Look in `Uncategorized/` folder
- Review `Sorting_Summary.md` for details

### Permission errors
Ensure you have read/write permissions:
```bash
chmod +x law_sorter.py
```

## 📄 Requirements

- Python 3.6+
- Standard library only (no external dependencies)
- Works on Windows, macOS, and Linux

## 🔐 Data Safety

- Source files are **never** deleted or modified
- All operations use `copy2` to preserve metadata
- Original files remain in source directory
- Safe to run multiple times (re-creates output)

## 📚 Use Cases

Perfect for:
- Organizing research notes about "Laws"
- Sorting chat logs discussing different law topics
- Deduplicating large collections of text files
- Creating structured knowledge bases
- Preparing files for further analysis

## 🤝 Contributing

To modify or extend:
1. Edit detection patterns for your use case
2. Add new folder categories
3. Customize reporting format
4. Extend with additional phases

## 📜 License

This tool is part of the Obsidian-AI-Claude project.

---

**Created by**: Claude (Anthropic)
**Version**: 1.0
**Last Updated**: 2025-11-06
