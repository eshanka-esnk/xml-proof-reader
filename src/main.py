import click
import os
import time
import sys
import tracemalloc
from src.app.core.ingest import ingest_style_guide
from src.app.core.parser import process_xml_file
from dotenv import load_dotenv


load_dotenv()

@click.group()
def cli():
    pass

@cli.command()
def ingest() -> None:
    click.echo("Starting ingestion process...")
    tracemalloc.start()
    start_time = time.time()
    try:
        pdf_path = os.getenv("STYLE_GUIDE_PATH")
        db_dir = os.getenv("CHROMA_DB_DIR")
        embedding_model = os.getenv("EMBEDDING_MODEL_NAME")
        ingest_style_guide(pdf_path, db_dir, embedding_model)
        end_time = time.time()
        _, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        click.echo("Ingestion completed successfully.")
        click.echo(f"\n--- Performance Metrics ---")
        click.echo(f"Time elapsed: {end_time - start_time:.2f} seconds")
        click.echo(f"Peak memory used: {peak_mem / (1024 * 1024):.2f} MB")
    except Exception as e:
        tracemalloc.stop()
        click.echo(f"Error during ingestion: {e}", err=True)
        sys.exit(1)

@cli.command()
@click.argument("input_file", type=click.Path(exists=True))
@click.option("--lang", default="en", help="Language tag in BCP-47 format (e.g. en, fr)")
def process(input_file: str, lang: str) -> None:
    """
    Process an XML file to identify and annotate errors based on the style guide. 
    The output will be saved as a new XML file with '.corrected' appended to the original filename.

    Args:
        input_file: The path to the XML file to analyze.
        lang: The language tag in BCP-47 format.

    Returns:
        None.
    """
    input_path, input_ext = os.path.splitext(input_file)
    output_file = f"{input_path}.corrected{input_ext}"
    click.echo(f"Processing '{input_file}' -> '{output_file}' [Language: {lang}]...")
    tracemalloc.start()
    start_time = time.time()
    try:
        process_xml_file(input_file, output_file, lang)
        end_time = time.time()
        _, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        click.echo("Processing completed successfully.")
        click.echo(f"\n--- Performance Metrics ---")
        click.echo(f"Time elapsed: {end_time - start_time:.2f} seconds")
        click.echo(f"Peak memory used: {peak_mem / (1024 * 1024):.2f} MB")
    except Exception as e:
        tracemalloc.stop()
        click.echo(f"Error during processing: {e}", err=True)
        sys.exit(1)

def main():
    if not os.path.exists(".env"):
        click.echo(
            "WARNING: .env file not found. Please copy .env.example to .env and fill in GEMINI_API_KEY.",
            err=True,
        )
    if not os.getenv("GEMINI_API_KEY"):
        click.echo("ERROR: GEMINI_API_KEY is missing. Please set it in the .env file.", err=True)
        sys.exit(1)
    cli()

if __name__ == "__main__":
    main()