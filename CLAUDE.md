# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based HTML transcript extractor that parses conversation transcripts from HTML files and outputs them in multiple formats (TXT, CSV, JSON). The tool supports two transcript sources:
- **tldv.io** - Meeting transcripts with word-level timestamps and real speaker names
- **fireflies.ai** - Meeting transcripts with sentence-level timestamps and generic speaker labels

## Project Structure

```
.
├── run-extractor.py          # Main extraction script
├── cli.py                     # CLI tool for easier usage
├── Makefile                   # Make commands for common tasks
├── requirements.txt           # Python dependencies
├── .gitignore                # Git ignore patterns
├── README.md                  # User documentation
├── CLAUDE.md                  # This file
├── examples/                  # Sample files and outputs
│   ├── div_tldv.html         # tldv.io sample
│   ├── div_fireflies.html    # fireflies.ai sample
│   ├── output/               # Processed sample outputs
│   └── README.md             # Examples documentation
└── .venv/                    # Python virtual environment
```

## Dependencies

The project uses a Python virtual environment (`.venv`) with the following key dependencies:
- `beautifulsoup4` (4.13.4) - HTML parsing
- `soupsieve` (2.7) - CSS selector support for BeautifulSoup
- Python 3.11

## Running the Script

### Using CLI Tool (Recommended)
```bash
# Activate virtual environment
source .venv/bin/activate

# Extract a file
python cli.py extract your-file.html

# Process example files
python cli.py example

# Clean outputs
python cli.py clean
```

### Using Makefile
```bash
make extract FILE=your-file.html
make example
make clean
```

### Direct Script Usage
```bash
# Activate virtual environment
source .venv/bin/activate

# Run with default file (div.html)
python run-extractor.py

# Run with a specific HTML file
python run-extractor.py div2.html
```

The script automatically detects the transcript format (tldv.io or fireflies.ai) and processes it accordingly.

## HTML Input Structure

### tldv.io Format
- `<p>` elements with `data-index` attributes (conversation blocks)
- `<span data-speaker="true">` - Speaker name (real names)
- `<span data-speaker="false">` - Conversation text (word-by-word segments)
- `data-time` attribute - Timestamp in milliseconds (word-level precision)
- `<a href="...">` - Links to timestamp URLs

### fireflies.ai Format
- `<div class="paragraph-root">` - Conversation block containers
- `<span class="name">` - Speaker labels (generic: "Speaker 1", "Speaker 2")
- `<span id="N-transcript-sentence">` - Complete sentences
- Timestamps encoded in CSS class names (`cap-time-START--END` format in seconds)
- No direct timestamp URLs in HTML

## Output Files

The script generates three output files in the project root:
- `conversacion.txt` - Human-readable transcript with timestamps
- `conversacion.csv` - Spreadsheet format with columns: Índice, Hablante, Texto, Tiempo (ms), Tiempo Formateado, URL
- `conversacion.json` - Structured JSON with full metadata

## Code Architecture

**Single-file script** (`run-extractor.py`) with clear functional separation:

1. **Format detection** (`detect_format`) - Auto-detects tldv.io vs fireflies.ai HTML structure
2. **Extraction (tldv.io)** (`extract_conversation_from_tldv`) - Parses tldv.io HTML with word-level timestamps and real speaker names
3. **Extraction (fireflies.ai)** (`extract_conversation_from_fireflies`) - Parses fireflies.ai HTML with sentence-level timestamps and generic speaker labels, including regex-based timestamp extraction from CSS classes
4. **Extraction (unified)** (`extract_conversation_from_html`) - Wrapper that detects format and calls appropriate extractor
5. **Time formatting** (`format_time_from_ms`) - Converts milliseconds to MM:SS or HH:MM:SS format
6. **URL extraction** (`extract_timestamp_url`) - Extracts tldv.io timestamp URLs (fireflies.ai URLs not accessible from static HTML)
7. **Output** (`save_conversation_to_file`) - Handles multiple output formats (text/csv/json)
8. **File processing** (`process_html_file`) - Main file handler with error handling and format detection
9. **Main execution** - Accepts command-line arguments, orchestrates extraction and saving with detailed console output including detected format

## Security Requirements

Per `.github/instructions/snyk_rules.instructions.md`, all new or modified code must be scanned with Snyk security tools and any issues must be fixed before completion.

## Modifying the Script

### Processing Different Files
Use command-line arguments instead of editing the code:
```bash
python run-extractor.py your-file.html
```

### Adding Support for New Formats
To add support for a new transcript format:
1. Add a new detection pattern in `detect_format()`
2. Create a new extractor function (e.g., `extract_conversation_from_newformat()`)
3. Update `extract_conversation_from_html()` to handle the new format
4. Ensure the extractor returns data in the standard format (list of dicts with keys: `index`, `speaker`, `text`, `time_ms`, `time_formatted`, `timestamp_url`)

### Changing Output Filenames
The output filenames are hardcoded in the main execution block. To change them, modify the `save_conversation_to_file()` calls (around line 253-255).
