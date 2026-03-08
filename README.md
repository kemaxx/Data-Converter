# Universal Data Converter CLI 🔄

A production-grade, memory-safe command-line tool designed for pure kinesis—seamlessly moving and transforming massive datasets between CSV, JSON, and YAML formats without exhausting system RAM.

Unlike standard scripts that load entire files into memory, this converter uses a Pipeline Pattern with Python generators and lazy evaluation to stream data. Whether the file is 10KB or 50GB, the memory footprint remains flat at $\mathcal{O}(1)$.

## ✨ Key Features

* **$\mathcal{O}(1)$ Memory Footprint:** Utilizes iterators and chunked writing to process files significantly larger than available system RAM.
* **Intelligent JSON Streaming:** Integrates `ijson` to parse massive standard JSON arrays iteratively, bypassing the memory limitations of Python's standard `json.load()`.
* **Automatic Encoding Detection:** Uses `chardet` to safely sample and identify file encodings (e.g., UTF-8, Latin-1) to prevent pipeline crashes on hidden characters.
* **Dynamic Type Inference:** Automatically detects and casts numeric and boolean strings in CSVs to their native Python data types during conversion.
* **Format Agnostic:** Uses dispatch mapping to seamlessly route data based on file extensions.

## 📁 Project Structure

```text
converters/
├── __init__.py
├── csv_handler.py    # Memory-safe CSV streaming and type inference
├── json_handler.py   # Iterative JSON parsing (ijson) and array writing
├── yaml_handler.py   # YAML list/dict mapping
└── convert.py        # CLI entry point and dispatch router