#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Meeting Transcript Extractor - CLI Tool
Command-line interface for extracting meeting transcripts
"""

import argparse
import sys
import os
import subprocess
import shutil

def extract_transcript(file_path, output_prefix=None):
    """Extract transcript from specified HTML file"""
    if not os.path.exists(file_path):
        print(f"❌ Error: File '{file_path}' not found")
        return False

    print(f"📂 Extracting transcript from {file_path}...")

    # Run the extractor
    result = subprocess.run(
        [sys.executable, 'run-extractor.py', file_path],
        capture_output=False
    )

    if result.returncode != 0:
        print("❌ Extraction failed")
        return False

    # If output prefix is provided, rename the files
    if output_prefix:
        try:
            if os.path.exists('conversacion.txt'):
                shutil.move('conversacion.txt', f'{output_prefix}.txt')
            if os.path.exists('conversacion.csv'):
                shutil.move('conversacion.csv', f'{output_prefix}.csv')
            if os.path.exists('conversacion.json'):
                shutil.move('conversacion.json', f'{output_prefix}.json')
            print(f"✅ Files saved with prefix: {output_prefix}")
        except Exception as e:
            print(f"⚠️  Warning: Could not rename files: {e}")

    return True

def process_examples():
    """Process sample files from examples/ folder"""
    print("🎯 Processing sample files from examples/...\n")

    # Create output directory
    os.makedirs('examples/output', exist_ok=True)

    # Process tldv.io sample
    print("=" * 50)
    print("Processing tldv.io sample...")
    print("=" * 50)
    if extract_transcript('examples/div_tldv.html'):
        try:
            shutil.move('conversacion.txt', 'examples/output/tldv_sample.txt')
            shutil.move('conversacion.csv', 'examples/output/tldv_sample.csv')
            shutil.move('conversacion.json', 'examples/output/tldv_sample.json')
        except Exception as e:
            print(f"⚠️  Warning: Could not move files: {e}")

    print("\n" + "=" * 50)
    print("Processing fireflies.ai sample...")
    print("=" * 50)

    # Process fireflies.ai sample
    if extract_transcript('examples/div_fireflies.html'):
        try:
            shutil.move('conversacion.txt', 'examples/output/fireflies_sample.txt')
            shutil.move('conversacion.csv', 'examples/output/fireflies_sample.csv')
            shutil.move('conversacion.json', 'examples/output/fireflies_sample.json')
        except Exception as e:
            print(f"⚠️  Warning: Could not move files: {e}")

    print("\n" + "=" * 50)
    print("✅ Sample files processed!")
    print("📁 Outputs saved to examples/output/")
    print("=" * 50)

def clean_outputs():
    """Remove generated output files"""
    print("🧹 Cleaning generated output files...")

    files_removed = 0
    for filename in ['conversacion.txt', 'conversacion.csv', 'conversacion.json']:
        if os.path.exists(filename):
            os.remove(filename)
            print(f"   ✓ Removed {filename}")
            files_removed += 1

    if files_removed == 0:
        print("   No files to clean")
    else:
        print(f"\n✅ Cleaned {files_removed} file(s)")

    if os.path.exists('examples/output'):
        print("\nℹ️  Note: Example outputs preserved in examples/output/")

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Meeting Transcript Extractor - Extract transcripts from tldv.io and fireflies.ai',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s extract div.html
  %(prog)s extract path/to/transcript.html -o my_meeting
  %(prog)s example
  %(prog)s clean
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Extract command
    extract_parser = subparsers.add_parser('extract', help='Extract transcript from HTML file')
    extract_parser.add_argument('file', help='Path to HTML file')
    extract_parser.add_argument(
        '-o', '--output',
        help='Output filename prefix (without extension)',
        default=None
    )

    # Example command
    subparsers.add_parser('example', help='Process sample files from examples/ folder')

    # Clean command
    subparsers.add_parser('clean', help='Remove generated conversacion.* files')

    # Parse arguments
    args = parser.parse_args()

    # Show help if no command provided
    if not args.command:
        parser.print_help()
        return

    # Execute commands
    if args.command == 'extract':
        extract_transcript(args.file, args.output)

    elif args.command == 'example':
        process_examples()

    elif args.command == 'clean':
        clean_outputs()

if __name__ == '__main__':
    main()
