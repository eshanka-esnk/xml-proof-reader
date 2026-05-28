import click
import os
from src.app.ingest import ingest_style_guide
from src.app.parser import process_xml_file

@click.group()
def cli():
    """AI Assignment CLI for Style Guide Enforcement"""
    pass

@cli.command()
def ingest():
    """Ingest the Style Guide PDF into the local ChromaDB vector store."""
    click.echo("Starting ingestion process...")
    try:
        ingest_style_guide()
        click.echo("Ingestion completed successfully.")
    except Exception as e:
        click.echo(f"Error during ingestion: {e}", err=True)

@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.argument('output_file', type=click.Path())
def process(input_file, output_file):
    """
    Process an XML file against the style guide.
    
    INPUT_FILE: The path to the XML file to analyze.
    OUTPUT_FILE: The path where the annotated XML will be saved.
    """
    click.echo(f"Processing '{input_file}' -> '{output_file}'...")
    try:
        process_xml_file(input_file, output_file)
        click.echo("Processing completed successfully.")
    except Exception as e:
        click.echo(f"Error during processing: {e}", err=True)

def main():
    # Make sure .env is created or remind user
    if not os.path.exists(".env"):
        click.echo("WARNING: .env file not found. Please copy .env.example to .env and fill in GEMINI_API_KEY.", err=True)
    cli()

if __name__ == "__main__":
    main()
