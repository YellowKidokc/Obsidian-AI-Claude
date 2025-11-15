# Obsidian-AI-Claude

## 🔮 Coherence Vault Law-Sorter v1

An intelligent file organization system for automatically sorting, deduplicating, and categorizing files containing references to Laws 1-10.

### Quick Start

1. **Setup example files for testing:**
   ```bash
   python setup_example.py
   ```

2. **Run the Law-Sorter:**
   ```bash
   python law_sorter.py
   ```

3. **Or organize your own files:**
   - Create a folder called `Master_Equation_Raw`
   - Add your Markdown/text files
   - Run `python law_sorter.py`

### Features

- **Intelligent Pattern Detection**: Automatically finds Law 1-10 references
- **Multi-Law Support**: Copies files to multiple folders if they reference multiple laws
- **Deduplication**: SHA-256 hashing to remove duplicate files
- **Comprehensive Reports**: Detailed sorting summary and duplicate reports
- **Story Correlation**: Optional phase to organize narrative/discussion files

### Documentation

For complete documentation, see [LAW_SORTER_README.md](LAW_SORTER_README.md)

### Files

- `law_sorter.py` - Main sorting and organization script
- `setup_example.py` - Creates example files for testing
- `LAW_SORTER_README.md` - Complete documentation

---

**Repository**: Obsidian-AI-Claude
**Purpose**: File organization tools for law-related content management