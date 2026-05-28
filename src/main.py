import click
import os
import time
import psutil
from src.app.core.ingest import ingest_style_guide
from src.app.core.parser import process_xml_file
from dotenv import load_dotenv


load_dotenv()

@click.group()
def cli():
    pass

@cli.command()
def ingest():
    click.echo("Starting ingestion process...")
    start_time = time.time()
    process_info = psutil.Process(os.getpid())
    start_mem = process_info.memory_info().rss / (1024 * 1024)
    
    try:
        pdf_path = os.getenv("STYLE_GUIDE_PATH")
        db_dir = os.getenv("CHROMA_DB_DIR")
        embedding_model = os.getenv("EMBEDDING_MODEL_NAME")
        ingest_style_guide(pdf_path, db_dir, embedding_model)
        
        end_time = time.time()
        end_mem = process_info.memory_info().rss / (1024 * 1024)
        
        click.echo("Ingestion completed successfully.")
        click.echo(f"\n--- Performance Metrics ---")
        click.echo(f"Time elapsed: {end_time - start_time:.2f} seconds")
        click.echo(f"Memory used:  {end_mem - start_mem:.2f} MB (Peak: {end_mem:.2f} MB)")
    except Exception as e:
        click.echo(f"Error during ingestion: {e}", err=True)

@cli.command()
@click.argument("input_file", type=click.Path(exists=True))
@click.option("--lang", default="en", help="Language tag in BCP-47 format (e.g. en, fr)")
def process(input_file, lang):
    """
    Process an XML file against the style guide.

    INPUT_FILE: The path to the XML file to analyze.
    """
    # Generate output file name with .corrected.xml suffix
    input_path, input_ext = os.path.splitext(input_file)
    output_file = f"{input_path}.corrected{input_ext}"
        
    click.echo(f"Processing '{input_file}' -> '{output_file}' [Language: {lang}]...")
    
    start_time = time.time()
    process_info = psutil.Process(os.getpid())
    start_mem = process_info.memory_info().rss / (1024 * 1024)
    
    try:
        process_xml_file(input_file, output_file, lang)
        
        end_time = time.time()
        end_mem = process_info.memory_info().rss / (1024 * 1024)
        
        click.echo("Processing completed successfully.")
        click.echo(f"\n--- Performance Metrics ---")
        click.echo(f"Time elapsed: {end_time - start_time:.2f} seconds")
        click.echo(f"Memory used:  {end_mem - start_mem:.2f} MB (Peak: {end_mem:.2f} MB)")
    except Exception as e:
        click.echo(f"Error during processing: {e}", err=True)

def main():
    if not os.path.exists(".env"):
        click.echo(
            "WARNING: .env file not found. Please copy .env.example to .env and fill in GEMINI_API_KEY.",
            err=True,
        )
    cli()

if __name__ == "__main__":
    main()