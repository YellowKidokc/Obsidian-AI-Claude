#!/usr/bin/env python3
"""
Coherence Vault Law-Sorter v1

Automatically organizes files containing references to Law 1-10 into
structured folders with deduplication and comprehensive reporting.
"""

import os
import re
import shutil
import hashlib
from pathlib import Path
from collections import defaultdict
from typing import List, Dict, Set, Tuple


class LawSorter:
    """Main class for organizing and deduplicating law-related files."""

    def __init__(self, source_dir: str = "Master_Equation_Raw",
                 dest_dir: str = "Cleaned_Laws",
                 enable_stories: bool = False):
        self.source_dir = Path(source_dir)
        self.dest_dir = Path(dest_dir)
        self.enable_stories = enable_stories

        # Define folder structure
        self.law_folders = [f"Law_{i}" for i in range(1, 11)]
        self.special_folders = ["Intro", "Outro", "Uncategorized"]
        self.all_folders = self.law_folders + self.special_folders

        # Regex patterns
        self.law_pattern = re.compile(r"\b[Ll]aw\s*(?:No\.?|#)?\s*(\d{1,2})\b")
        self.intro_pattern = re.compile(r"\b[Ii]ntroduction\s+to\s+the\s+[Ll]aws\b")
        self.outro_pattern = re.compile(r"\b([Ss]ummary|[Cc]onclusion|[Oo]utro)\b")
        self.story_pattern = re.compile(r"\b([Ss]tory|[Dd]iscussion|[Cc]hat)\b")

        # Tracking structures
        self.file_hashes: Dict[str, str] = {}
        self.duplicates: List[Tuple[str, str]] = []
        self.multi_law_files: List[Tuple[str, List[str]]] = []
        self.orphan_files: List[str] = []
        self.folder_counts: Dict[str, int] = defaultdict(int)
        self.processed_count = 0

    def create_folder_structure(self):
        """Create the destination folder structure."""
        print(f"📁 Creating folder structure in {self.dest_dir}/")
        self.dest_dir.mkdir(exist_ok=True)

        for folder in self.all_folders:
            folder_path = self.dest_dir / folder
            folder_path.mkdir(exist_ok=True)
            print(f"   ✓ Created {folder}/")

        print()

    def compute_file_hash(self, file_path: Path) -> str:
        """Compute SHA-256 hash of file content."""
        sha256_hash = hashlib.sha256()
        try:
            with open(file_path, "rb") as f:
                for byte_block in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(byte_block)
            return sha256_hash.hexdigest()
        except Exception as e:
            print(f"   ⚠️  Error hashing {file_path.name}: {e}")
            return ""

    def read_file_safely(self, file_path: Path) -> str:
        """Read file content with error handling."""
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()
        except Exception as e:
            print(f"   ⚠️  Error reading {file_path.name}: {e}")
            return ""

    def detect_destinations(self, file_path: Path, content: str) -> List[str]:
        """Determine which folders a file should be sorted into."""
        destinations = []

        # Check for intro
        if self.intro_pattern.search(content) or \
           re.search(r"\b[Ii]ntro\b", file_path.name):
            destinations.append("Intro")
            return destinations  # Intro files go only to Intro

        # Check for outro
        if self.outro_pattern.search(content):
            destinations.append("Outro")
            return destinations  # Outro files go only to Outro

        # Check for law references
        matches = self.law_pattern.findall(content)
        if matches:
            law_numbers = set()
            for match in matches:
                try:
                    law_num = int(match)
                    if 1 <= law_num <= 10:
                        law_numbers.add(law_num)
                except ValueError:
                    continue

            for num in sorted(law_numbers):
                destinations.append(f"Law_{num}")

        # If no matches, mark as uncategorized
        if not destinations:
            destinations.append("Uncategorized")
            self.orphan_files.append(file_path.name)

        return destinations

    def copy_file_to_destinations(self, source_path: Path,
                                  destinations: List[str],
                                  file_hash: str) -> bool:
        """Copy file to all destination folders, checking for duplicates."""
        file_name = source_path.name
        is_duplicate = False

        # Check if this hash already exists
        if file_hash in self.file_hashes:
            original_file = self.file_hashes[file_hash]
            self.duplicates.append((file_name, original_file))
            is_duplicate = True
            return False  # Don't copy duplicates

        # Record this hash
        self.file_hashes[file_hash] = file_name

        # Copy to all destinations
        for dest_folder in destinations:
            dest_path = self.dest_dir / dest_folder / file_name

            # Handle name collisions
            counter = 1
            original_dest_path = dest_path
            while dest_path.exists():
                stem = original_dest_path.stem
                suffix = original_dest_path.suffix
                dest_path = original_dest_path.parent / f"{stem}_{counter}{suffix}"
                counter += 1

            try:
                shutil.copy2(source_path, dest_path)
                self.folder_counts[dest_folder] += 1
            except Exception as e:
                print(f"   ⚠️  Error copying to {dest_folder}: {e}")

        return True

    def phase_1_sort_files(self):
        """Phase 1: Sort files into appropriate folders."""
        print("=" * 60)
        print("PHASE 1: Sorting Files by Law References")
        print("=" * 60)

        if not self.source_dir.exists():
            print(f"❌ Source directory '{self.source_dir}' does not exist!")
            print(f"   Please create it and add your files, then run again.")
            return

        # Get all files
        all_files = []
        for root, _, files in os.walk(self.source_dir):
            for file in files:
                file_path = Path(root) / file
                # Skip hidden files and non-text files
                if not file.startswith('.') and file_path.is_file():
                    all_files.append(file_path)

        if not all_files:
            print(f"⚠️  No files found in '{self.source_dir}/'")
            return

        print(f"📊 Found {len(all_files)} files to process\n")

        # Process each file
        for file_path in all_files:
            self.processed_count += 1
            print(f"[{self.processed_count}/{len(all_files)}] Processing: {file_path.name}")

            # Read content
            content = self.read_file_safely(file_path)
            if not content:
                continue

            # Compute hash for deduplication
            file_hash = self.compute_file_hash(file_path)
            if not file_hash:
                continue

            # Determine destinations
            destinations = self.detect_destinations(file_path, content)

            # Track multi-law files
            if len(destinations) > 1 and "Uncategorized" not in destinations:
                self.multi_law_files.append((file_path.name, destinations))
                print(f"   📌 Multiple laws detected: {', '.join(destinations)}")

            # Copy to destinations
            copied = self.copy_file_to_destinations(file_path, destinations, file_hash)

            if copied:
                print(f"   ✓ Copied to: {', '.join(destinations)}")
            else:
                print(f"   🔄 Duplicate detected, skipped")

        print(f"\n✅ Phase 1 complete: {self.processed_count} files processed\n")

    def phase_2_generate_reports(self):
        """Phase 2: Generate duplicate and sorting reports."""
        print("=" * 60)
        print("PHASE 2: Generating Reports")
        print("=" * 60)

        # Generate Duplicates Report
        duplicates_report_path = self.dest_dir / "Duplicates_Report.txt"
        with open(duplicates_report_path, "w", encoding="utf-8") as f:
            f.write("=" * 60 + "\n")
            f.write("DUPLICATE FILES REPORT\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"Total duplicates found: {len(self.duplicates)}\n\n")

            if self.duplicates:
                f.write("The following duplicate files were detected:\n")
                f.write("(Duplicate → Original)\n\n")
                for dup_file, orig_file in self.duplicates:
                    f.write(f"  • {dup_file} → {orig_file}\n")
            else:
                f.write("No duplicates found!\n")

        print(f"✓ Created {duplicates_report_path.name}")

        # Generate Sorting Summary
        summary_path = self.dest_dir / "Sorting_Summary.md"
        with open(summary_path, "w", encoding="utf-8") as f:
            f.write("# Coherence Vault Law-Sorter Summary\n\n")
            f.write(f"**Date:** {self._get_timestamp()}\n\n")
            f.write("---\n\n")

            f.write("## 📊 Overview\n\n")
            f.write(f"- **Total files processed:** {self.processed_count}\n")
            f.write(f"- **Unique files:** {len(self.file_hashes)}\n")
            f.write(f"- **Duplicates removed:** {len(self.duplicates)}\n")
            f.write(f"- **Multi-law files:** {len(self.multi_law_files)}\n")
            f.write(f"- **Orphaned files:** {len(self.orphan_files)}\n\n")

            f.write("---\n\n")
            f.write("## 📁 Files per Folder\n\n")
            for folder in self.all_folders:
                count = self.folder_counts.get(folder, 0)
                f.write(f"- **{folder}:** {count} files\n")

            f.write("\n---\n\n")

            # Multi-law files
            if self.multi_law_files:
                f.write("## 🔀 Files Matching Multiple Laws\n\n")
                f.write("These files were copied to multiple folders:\n\n")
                for file_name, destinations in self.multi_law_files:
                    f.write(f"- **{file_name}**\n")
                    f.write(f"  - Folders: {', '.join(destinations)}\n")
            else:
                f.write("## 🔀 Files Matching Multiple Laws\n\n")
                f.write("No files matched multiple laws.\n")

            f.write("\n---\n\n")

            # Orphan files
            if self.orphan_files:
                f.write("## ❓ Uncategorized Files\n\n")
                f.write("These files did not match any law pattern:\n\n")
                for orphan in self.orphan_files:
                    f.write(f"- {orphan}\n")
            else:
                f.write("## ❓ Uncategorized Files\n\n")
                f.write("All files were successfully categorized!\n")

            f.write("\n---\n\n")
            f.write("*Report generated by Coherence Vault Law-Sorter v1*\n")

        print(f"✓ Created {summary_path.name}")
        print()

    def phase_3_correlation_pass(self):
        """Phase 3 (Optional): Find story/discussion files related to each law."""
        if not self.enable_stories:
            return

        print("=" * 60)
        print("PHASE 3: Correlation Pass (Finding Story Files)")
        print("=" * 60)

        for law_num in range(1, 11):
            law_folder = self.dest_dir / f"Law_{law_num}"
            stories_folder = law_folder / "Stories"

            # Search source for story files related to this law
            story_files_found = 0

            for root, _, files in os.walk(self.source_dir):
                for file in files:
                    file_path = Path(root) / file
                    if not file_path.is_file() or file.startswith('.'):
                        continue

                    content = self.read_file_safely(file_path)
                    if not content:
                        continue

                    # Check if file mentions this law AND contains story keywords
                    law_match = re.search(rf"\b[Ll]aw\s*(?:No\.?|#)?\s*0?{law_num}\b", content)
                    story_match = self.story_pattern.search(content) or \
                                 self.story_pattern.search(file_path.name)

                    if law_match and story_match:
                        if not stories_folder.exists():
                            stories_folder.mkdir(exist_ok=True)

                        dest_path = stories_folder / file_path.name
                        counter = 1
                        original_dest = dest_path
                        while dest_path.exists():
                            stem = original_dest.stem
                            suffix = original_dest.suffix
                            dest_path = original_dest.parent / f"{stem}_{counter}{suffix}"
                            counter += 1

                        shutil.copy2(file_path, dest_path)
                        story_files_found += 1

            if story_files_found > 0:
                print(f"✓ Law_{law_num}: Found {story_files_found} story files")

        print()

    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def run(self):
        """Execute all phases of the law sorting process."""
        print("\n" + "=" * 60)
        print("🔮 COHERENCE VAULT LAW-SORTER V1")
        print("=" * 60)
        print()

        # Create folder structure
        self.create_folder_structure()

        # Phase 1: Sort files
        self.phase_1_sort_files()

        # Phase 2: Generate reports
        self.phase_2_generate_reports()

        # Phase 3: Optional correlation pass
        if self.enable_stories:
            self.phase_3_correlation_pass()

        # Final summary
        print("=" * 60)
        print("✨ ALL PHASES COMPLETE")
        print("=" * 60)
        print(f"\n📊 Summary:")
        print(f"   • Files processed: {self.processed_count}")
        print(f"   • Unique files: {len(self.file_hashes)}")
        print(f"   • Duplicates removed: {len(self.duplicates)}")
        print(f"   • Multi-law files: {len(self.multi_law_files)}")
        print(f"   • Uncategorized files: {len(self.orphan_files)}")
        print(f"\n📁 Results saved to: {self.dest_dir}/")
        print(f"   • See Sorting_Summary.md for detailed breakdown")
        print(f"   • See Duplicates_Report.txt for duplicate info")
        print("\n" + "=" * 60 + "\n")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Coherence Vault Law-Sorter v1 - Organize law-related files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python law_sorter.py
  python law_sorter.py --source MyFiles --dest OrganizedLaws
  python law_sorter.py --enable-stories
        """
    )

    parser.add_argument(
        "--source",
        default="Master_Equation_Raw",
        help="Source directory containing files to sort (default: Master_Equation_Raw)"
    )

    parser.add_argument(
        "--dest",
        default="Cleaned_Laws",
        help="Destination directory for organized files (default: Cleaned_Laws)"
    )

    parser.add_argument(
        "--enable-stories",
        action="store_true",
        help="Enable Phase 3: Find and organize story/discussion files"
    )

    args = parser.parse_args()

    sorter = LawSorter(
        source_dir=args.source,
        dest_dir=args.dest,
        enable_stories=args.enable_stories
    )

    sorter.run()


if __name__ == "__main__":
    main()
