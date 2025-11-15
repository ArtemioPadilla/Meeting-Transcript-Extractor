# Meeting Transcript Extractor

A Python tool that automatically extracts conversation transcripts from HTML files and converts them into clean, readable formats. Perfect for archiving online meeting transcripts from popular platforms like tldv.io and fireflies.ai.

## Features

**Multi-Platform Support**
- Automatically detects and parses transcripts from tldv.io and fireflies.ai
- No manual configuration needed - just point it at your HTML file

**Multiple Output Formats**
- **TXT** - Human-readable transcript with timestamps
- **CSV** - Spreadsheet-compatible for data analysis
- **JSON** - Structured data for programmatic use

**Rich Metadata**
- Speaker identification
- Precise timestamps (word-level for tldv.io, sentence-level for fireflies.ai)
- Duration calculation
- Participant statistics

**Smart Extraction**
- Handles different HTML structures automatically
- Preserves conversation flow and context
- Cleans up HTML artifacts and formatting

## Quick Start

### Prerequisites

- Python 3.11+
- Virtual environment (included in the repo)

### Installation

1. Clone or download this repository

2. Activate the virtual environment:
```bash
source .venv/bin/activate
```

3. (Optional) Install dependencies:
```bash
pip install -r requirements.txt
# or
make install
```

4. Try it out with example files:
```bash
python cli.py example
# or
make example
```

That's it! You can now process your own HTML transcripts.

## Usage

### Option 1: Python CLI Tool (Recommended)

The CLI tool provides a convenient interface with additional features:

```bash
# Extract a specific file
python cli.py extract your-transcript.html

# Extract with custom output name
python cli.py extract meeting.html -o team_standup

# Process example files
python cli.py example

# Clean generated files
python cli.py clean

# Show help
python cli.py --help
```

### Option 2: Makefile (Unix/Linux/macOS)

Quick commands using Make:

```bash
# Extract a specific file
make extract FILE=your-transcript.html

# Process example files
make example

# Clean generated files
make clean

# Show help
make help
```

### Option 3: Direct Script Usage

Process files directly with the Python script:

```bash
# Process default file (div.html)
python run-extractor.py

# Process a specific file
python run-extractor.py your-transcript.html
```

### Example Output

```
🚀 Iniciando extractor de conversaciones...

📂 Procesando archivo div2.html...
🔍 Formato detectado: fireflies.ai

✅ Se encontraron 88 intervenciones

=== CONVERSACIÓN EXTRAÍDA ===

[00:00] Speaker 1: Buenas tardes.
[00:01] Speaker 2: Hola, ¿Cómo estás?
...

📈 Estadísticas:
   👥 Participantes: 2
   💬 Total intervenciones: 88
   ⏱️  Duración aproximada: 21:34

🎉 Proceso completado!
```

## Output Files

The script generates three files in the project directory:

### conversacion.txt
Clean, readable transcript format:
```
=== TRANSCRIPCIÓN DE CONVERSACIÓN ===

[00:42] John Doe: Hello everyone
[00:45] Jane Smith: Hi, thanks for joining
```

### conversacion.csv
Spreadsheet format with columns:
- Index
- Speaker
- Text
- Time (ms)
- Time Formatted
- URL (when available)

### conversacion.json
Structured JSON with complete metadata:
```json
[
  {
    "index": 0,
    "speaker": "John Doe",
    "text": "Hello everyone",
    "time_ms": 42545,
    "time_formatted": "00:42",
    "timestamp_url": "https://tldv.io/app/meetings?t=42.545"
  }
]
```

## Supported Platforms

### tldv.io
- ✅ Real speaker names
- ✅ Word-level timestamps
- ✅ Clickable timestamp URLs
- ✅ Millisecond precision

### fireflies.ai
- ✅ Generic speaker labels (Speaker 1, Speaker 2)
- ✅ Sentence-level timestamps
- ✅ Second precision
- ℹ️ Note: Timestamp URLs not available in static HTML

## Try It Out with Examples

The `examples/` folder contains sample HTML files in both formats. Perfect for testing or learning:

```bash
# Process both sample files
python cli.py example
# or
make example

# Outputs will be saved to examples/output/
```

Sample files included:
- `examples/div_tldv.html` - tldv.io format sample
- `examples/div_fireflies.html` - fireflies.ai format sample

See [`examples/README.md`](examples/README.md) for more details.

## How to Get HTML Files

### From tldv.io
1. Open your meeting recording in tldv.io
2. Navigate to the transcript section
3. Right-click → "Inspect Element"
4. Find the transcript container div
5. Right-click the div → "Copy" → "Copy outerHTML"
6. Save to a `.html` file

### From fireflies.ai
1. Open your meeting in fireflies.ai
2. Navigate to the transcript view
3. Right-click → "Inspect Element"
4. Locate the transcript container
5. Copy the HTML and save to a file

## Advanced Usage

### Programmatic Use

You can also import and use the functions in your own scripts:

```python
from run_extractor import extract_conversation_from_html, detect_format

with open('your-file.html', 'r') as f:
    html_content = f.read()

conversation = extract_conversation_from_html(html_content)

for entry in conversation:
    print(f"[{entry['time_formatted']}] {entry['speaker']}: {entry['text']}")
```

### Custom Output Filenames

Edit the main execution block in `run-extractor.py` to customize output filenames:

```python
save_conversation_to_file(conversation, 'my-meeting.txt', 'text')
save_conversation_to_file(conversation, 'my-meeting.csv', 'csv')
save_conversation_to_file(conversation, 'my-meeting.json', 'json')
```

## Architecture

The tool uses a modular architecture with automatic format detection:

```
HTML Input → Format Detection → Platform-Specific Parser → Unified Output
                  ↓
            [tldv.io / fireflies.ai]
                  ↓
         [TXT / CSV / JSON]
```

Key components:
- **detect_format()** - Auto-identifies the transcript source
- **extract_conversation_from_tldv()** - Parses tldv.io HTML
- **extract_conversation_from_fireflies()** - Parses fireflies.ai HTML
- **format_time_from_ms()** - Converts milliseconds to readable timestamps

## Dependencies

- `beautifulsoup4` (4.13.4) - HTML parsing
- `soupsieve` (2.7) - CSS selector support
- Python 3.11+

All dependencies are pre-installed in the included virtual environment.

## Troubleshooting

### No conversations found
- Verify the HTML file contains the complete transcript section
- Check that you copied the correct container element
- Ensure the file encoding is UTF-8

### Wrong format detected
- The tool looks for specific HTML patterns
- Make sure you copied the transcript container, not just text
- Try copying a larger section of the page HTML

### Encoding errors
- Save HTML files with UTF-8 encoding
- On Windows, use `encoding='utf-8'` when saving files

## Contributing

Want to add support for another platform? Follow these steps:

1. Add detection pattern in `detect_format()`
2. Create new extractor function (e.g., `extract_conversation_from_zoom()`)
3. Update `extract_conversation_from_html()` to handle the new format
4. Return data matching the standard structure

## License

This tool is provided as-is for personal use in extracting and archiving your own meeting transcripts.

## Privacy Note

This tool processes HTML files locally on your machine. No data is sent to external servers. All processing happens offline, ensuring your meeting transcripts remain private.

---

**Note**: Make sure you have the right to extract and store transcripts from your meetings. Respect privacy and confidentiality agreements.
