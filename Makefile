.PHONY: help extract example clean install

# Default target
help:
	@echo "Meeting Transcript Extractor - Available Commands"
	@echo ""
	@echo "Usage: make [command] [arguments]"
	@echo ""
	@echo "Commands:"
	@echo "  help           Show this help message"
	@echo "  extract FILE=  Extract transcript from specified HTML file"
	@echo "  example        Process sample files from examples/ folder"
	@echo "  clean          Remove all generated conversacion.* output files"
	@echo "  install        Install dependencies from requirements.txt"
	@echo ""
	@echo "Examples:"
	@echo "  make extract FILE=div.html"
	@echo "  make extract FILE=path/to/transcript.html"
	@echo "  make example"
	@echo "  make clean"

# Extract transcript from specified file
extract:
ifndef FILE
	@echo "Error: FILE parameter is required"
	@echo "Usage: make extract FILE=path/to/file.html"
	@exit 1
endif
	@echo "Extracting transcript from $(FILE)..."
	@source .venv/bin/activate && python run-extractor.py $(FILE)

# Process sample files
example:
	@echo "Processing sample files from examples/..."
	@echo ""
	@echo "Processing tldv.io sample..."
	@source .venv/bin/activate && python run-extractor.py examples/div_tldv.html
	@mkdir -p examples/output
	@mv conversacion.txt examples/output/tldv_sample.txt
	@mv conversacion.csv examples/output/tldv_sample.csv
	@mv conversacion.json examples/output/tldv_sample.json
	@echo ""
	@echo "Processing fireflies.ai sample..."
	@source .venv/bin/activate && python run-extractor.py examples/div_fireflies.html
	@mv conversacion.txt examples/output/fireflies_sample.txt
	@mv conversacion.csv examples/output/fireflies_sample.csv
	@mv conversacion.json examples/output/fireflies_sample.json
	@echo ""
	@echo "Sample files processed! Outputs saved to examples/output/"

# Clean generated files
clean:
	@echo "Cleaning generated output files..."
	@rm -f conversacion.txt conversacion.csv conversacion.json
	@echo "Cleaned conversacion.* files from project root"
	@if [ -d "examples/output" ]; then \
		echo "Note: Examples outputs preserved in examples/output/"; \
	fi

# Install dependencies
install:
	@echo "Installing dependencies..."
	@source .venv/bin/activate && pip install -r requirements.txt
	@echo "Dependencies installed successfully!"
