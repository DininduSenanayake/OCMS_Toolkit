'''
ocms_toolkit.py - Oxford Centre for Microbiome Studies Toolkit
==============================================================

A collection of bioinformatics pipelines for microbiome studies.

Available Pipelines:
    fastqc      - Run FastQC quality control on sequencing reads
    sra         - Download data from SRA/ENA repositories
    subsample   - Subsample FASTQ files to specified depth

Usage:
    ocms_toolkit <pipeline> <command> [options]
    ocms_toolkit --help
    ocms_toolkit --version

Examples:
    ocms_toolkit fastqc make full
    ocms_toolkit sra make ena
    ocms_toolkit subsample config

For pipeline-specific help:
    ocms_toolkit <pipeline> --help
'''

import os
import sys
import importlib.util
import glob
import cgatcore.iotools as iotools

# Version information
__version__ = "1.0.1"


def get_available_pipelines():
    """Find all available pipeline modules."""
    path = os.path.dirname(os.path.abspath(__file__))
    pipeline_files = glob.glob(os.path.join(path, "pipeline_*.py"))
    pipelines = []
    for f in pipeline_files:
        basename = os.path.basename(f)
        # Extract pipeline name (remove 'pipeline_' prefix and '.py' suffix)
        pipeline_name = basename[9:-3]  # len('pipeline_') = 9, len('.py') = 3
        pipelines.append(pipeline_name)
    return sorted(pipelines)


def print_help():
    """Print main help message."""
    print(__doc__)
    
    # Try to list available pipelines
    try:
        available = get_available_pipelines()
        if available:
            print("\nInstalled Pipelines:")
            for pipeline in available:
                print(f"    {pipeline}")
    except Exception:
        pass
    
    print("\nFor more information:")
    print("    GitHub: https://github.com/OxfordCMS/OCMS_Toolkit")
    print("    Issues: https://github.com/OxfordCMS/OCMS_Toolkit/issues")


def print_version():
    """Print version information."""
    print(f"ocms_toolkit version {__version__}")
    print("Oxford Centre for Microbiome Studies Toolkit - A collection of bioinformatics pipelines for microbiome studies")


def main(argv=None):
    """Main entry point for ocms_toolkit."""
    
    if argv is None:
        argv = sys.argv
    
    # Handle no arguments or help flags
    if len(argv) == 1:
        print_help()
        return 0
    
    command = argv[1]
    
    # Handle version flag
    if command in ["--version", "-v"]:
        print_version()
        return 0
    
    # Handle help flag
    if command in ["--help", "-h"]:
        print_help()
        return 0
    
    # Get the pipeline name
    if command in ["new_project", "rename_and_link"]:
        pipeline = command
    else:
        pipeline = f"pipeline_{command}"
    
    # Remove 'ocms_toolkit' from sys.argv so pipeline sees correct arguments
    del sys.argv[0]
    
    # Load and execute the pipeline module
    try:
        # Get the package directory
        package_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Try to find the module
        spec = importlib.util.find_spec(f".{pipeline}", package="ocmstoolkit")
        
        if spec is None:
            # Try to load from file path directly
            module_path = os.path.join(package_dir, f"{pipeline}.py")
            if os.path.exists(module_path):
                spec = importlib.util.spec_from_file_location(pipeline, module_path)
            else:
                print(f"Error: Pipeline '{command}' not found.", file=sys.stderr)
                print(f"\nAvailable pipelines:", file=sys.stderr)
                for p in get_available_pipelines():
                    print(f"    {p}", file=sys.stderr)
                print(f"\nUse 'ocms_toolkit --help' for more information.", file=sys.stderr)
                return 1
        
        # Load and execute the module
        module = importlib.util.module_from_spec(spec)
        sys.modules[pipeline] = module
        spec.loader.exec_module(module)
        
        # Check if module has main function
        if not hasattr(module, 'main'):
            print(f"Error: Pipeline '{command}' does not have a main() function.", file=sys.stderr)
            return 1
        
        # Call the pipeline's main function
        return module.main(sys.argv) or 0
        
    except ImportError as e:
        print(f"Error: Could not import pipeline '{command}': {e}", file=sys.stderr)
        print(f"Make sure all dependencies are installed.", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error running pipeline '{command}': {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
