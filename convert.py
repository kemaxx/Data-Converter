import argparse
import logging
import os
import sys

# Import our handlers
import csv_handler
import json_handler
import yaml_handler

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Route maps based on file extensions
READERS = {
    '.csv': csv_handler.read_csv,
    '.json': json_handler.read_json,
    '.yaml': yaml_handler.read_yaml,
    '.yml': yaml_handler.read_yaml
}

WRITERS = {
    '.csv': csv_handler.write_csv,
    '.json': json_handler.write_json,
    '.yaml': yaml_handler.write_yaml,
    '.yml': yaml_handler.write_yaml
}

def main():
    parser = argparse.ArgumentParser(description="Universal Data Converter CLI")
    parser.add_argument("input_file", help="Path to the input file")
    parser.add_argument("output_file", help="Path to the output file")
    args = parser.parse_args()

    # 1. Detect Extensions
    _, input_ext = os.path.splitext(args.input_file.lower())
    _, output_ext = os.path.splitext(args.output_file.lower())

    if input_ext not in READERS or output_ext not in WRITERS:
        logger.error("Unsupported file format. Use .csv, .json, or .yaml")
        sys.exit(1)

    # 2. Get the correct functions
    read_func = READERS[input_ext]
    write_func = WRITERS[output_ext]

    logger.info(f"Starting conversion: {input_ext.upper()} -> {output_ext.upper()}")

    # 3. Execute the Pipeline!
    try:
        data_stream = read_func(args.input_file)
        write_func(args.output_file, data_stream)
        logger.info(f"Successfully created {args.output_file}")
    except FileNotFoundError:
        logger.error(f"Could not find input file: {args.input_file}")
    except Exception as e:
        logger.error(f"Conversion failed: {e}", exc_info=True)

if __name__ == "__main__":
    main()