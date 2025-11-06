#!/usr/bin/env python3
"""
Example Setup Script for Law-Sorter Testing

This script creates sample files to demonstrate the Law-Sorter functionality.
Run this before running law_sorter.py to see how it works.
"""

import os
from pathlib import Path


def create_example_files():
    """Create example files for testing the Law-Sorter."""

    # Create source directory
    source_dir = Path("Master_Equation_Raw")
    source_dir.mkdir(exist_ok=True)

    print("📝 Creating example files for testing...\n")

    # Example files with different law references
    examples = [
        # Single law references
        {
            "name": "understanding_law1.md",
            "content": """# Understanding Law 1

This document explores the fundamental principles of Law 1.
Law 1 states that consciousness creates reality through observation.
The implications of this law are profound and far-reaching.
"""
        },
        {
            "name": "law2_applications.md",
            "content": """# Practical Applications of Law No. 2

Law 2 deals with the principle of correspondence.
As above, so below. This law #2 shows us the fractal nature of reality.
"""
        },
        {
            "name": "law_3_deep_dive.md",
            "content": """# Deep Dive into Law 3

Exploring Law 3 and its relationship to vibration.
Everything in the universe vibrates at specific frequencies.
Law No. 3 is essential for understanding energy work.
"""
        },

        # Multi-law references
        {
            "name": "laws_1_to_3_overview.md",
            "content": """# Overview of Laws 1-3

This document discusses the relationship between Law 1, Law 2, and Law 3.
Together, these three laws form the foundation of the system.

Law 1: Consciousness and observation
Law 2: Correspondence and fractals
Law 3: Vibration and frequency
"""
        },
        {
            "name": "comparing_law5_and_law7.md",
            "content": """# Comparing Law 5 and Law 7

An analysis of how Law No. 5 (Rhythm) interacts with Law #7 (Gender).
Both laws demonstrate polarity in different ways.
"""
        },

        # Intro file
        {
            "name": "introduction_to_the_laws.md",
            "content": """# Introduction to the Laws

Welcome to this comprehensive guide on the fundamental laws.
This introduction will help you understand the framework.
Each law builds upon the previous ones.
"""
        },

        # Outro file
        {
            "name": "summary_and_conclusion.md",
            "content": """# Summary and Conclusion

This summary brings together all the concepts we've explored.
In conclusion, these laws provide a complete framework.
May these teachings serve you well.
"""
        },

        # Story file (for Phase 3 correlation)
        {
            "name": "law4_personal_story.md",
            "content": """# My Personal Story with Law 4

This is a discussion about my experience applying Law 4.
The story begins when I first learned about polarity.
Through this chat, I'll share what happened next.
Law No. 4 completely transformed my understanding.
"""
        },

        # Another story file
        {
            "name": "law8_chat_transcript.md",
            "content": """# Chat Transcript: Exploring Law 8

[User]: Can you explain Law 8?
[AI]: Law 8 deals with cause and effect.
[User]: That's fascinating! Tell me a story about it.
[AI]: Here's a discussion of how I've seen it work...
"""
        },

        # Uncategorized file (no law reference)
        {
            "name": "random_notes.md",
            "content": """# Random Thoughts

These are just some random notes.
Nothing specific about any particular concept.
Just general musings and ideas.
"""
        },

        # Duplicate file (same content as law2_applications.md)
        {
            "name": "law2_applications_copy.md",
            "content": """# Practical Applications of Law No. 2

Law 2 deals with the principle of correspondence.
As above, so below. This law #2 shows us the fractal nature of reality.
"""
        },

        # More law references
        {
            "name": "law6_meditation.md",
            "content": """# Meditation on Law 6

Law 6 teaches us about cause and effect.
Every action has a corresponding reaction.
Understanding law #6 helps us make better choices.
"""
        },
        {
            "name": "law9_principles.md",
            "content": """# Principles of Law 9

Law No. 9 is about periodicity and cycles.
Everything flows in and out, rises and falls.
"""
        },
        {
            "name": "law10_mastery.md",
            "content": """# Mastering Law 10

Law 10 represents the culmination of all previous laws.
This is where theory meets practice.
Law #10 shows us how to integrate everything.
"""
        },

        # Edge case: Law number with different formatting
        {
            "name": "law_01_alternate.md",
            "content": """# Alternate Perspective on Law 01

Looking at Law 01 from a different angle.
The same principles apply to law 1.
"""
        },
    ]

    # Create the example files
    for example in examples:
        file_path = source_dir / example["name"]
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(example["content"])
        print(f"   ✓ Created {example['name']}")

    print(f"\n✅ Created {len(examples)} example files in {source_dir}/")
    print("\nYou can now run:")
    print("   python law_sorter.py")
    print("\nOr with story correlation:")
    print("   python law_sorter.py --enable-stories")
    print()


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🔮 LAW-SORTER EXAMPLE SETUP")
    print("=" * 60)
    print()

    create_example_files()
