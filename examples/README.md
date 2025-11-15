# Example Transcripts

This directory contains sample HTML files demonstrating the transcript formats supported by the extractor, along with their processed outputs.

## Sample Files

### div_tldv.html
Sample transcript in **tldv.io** format featuring:
- Real speaker names (Alice Johnson, Bob Smith)
- Word-level timestamps with millisecond precision
- Clickable timestamp URLs
- 4 conversation entries

**Content:** A brief project planning meeting discussing quarterly timelines.

### div_fireflies.html
Sample transcript in **fireflies.ai** format featuring:
- Generic speaker labels (Speaker 1, Speaker 2)
- Sentence-level timestamps with second precision
- Color-coded speaker badges
- 4 conversation entries

**Content:** The same meeting conversation as the tldv sample, demonstrating format differences.

## Output Files

The `output/` directory contains the processed results from both sample files:

### tldv.io Outputs
- `tldv_sample.txt` - Human-readable transcript
- `tldv_sample.csv` - Spreadsheet format with metadata
- `tldv_sample.json` - Structured JSON data

### fireflies.ai Outputs
- `fireflies_sample.txt` - Human-readable transcript
- `fireflies_sample.csv` - Spreadsheet format with metadata
- `fireflies_sample.json` - Structured JSON data

## Processing Samples

### Using the CLI Tool
```bash
python cli.py example
```

### Using Make
```bash
make example
```

### Manual Processing
```bash
# Process tldv.io sample
python run-extractor.py examples/div_tldv.html

# Process fireflies.ai sample
python run-extractor.py examples/div_fireflies.html
```

## Comparing Formats

You can compare the outputs to see how each platform handles:

**tldv.io:**
- Real participant names
- Precise word-level timing
- Timestamp URLs for navigation

**fireflies.ai:**
- Generic speaker identification
- Sentence-level timing ranges
- No direct timestamp URLs in static HTML

Both formats produce the same output structure (TXT/CSV/JSON), making it easy to work with transcripts from either platform.

## Using These as Templates

These sample files can serve as templates if you need to:
1. Test the extractor with known data
2. Understand the HTML structure required
3. Create mock transcripts for development
4. Verify the tool works before processing real meetings

## Privacy Note

These samples use fictional names and generic meeting content. When working with real meeting transcripts, ensure you:
- Have permission to extract and store the data
- Respect participant privacy and confidentiality
- Follow your organization's data handling policies
- Use `.gitignore` to keep sensitive transcripts private
