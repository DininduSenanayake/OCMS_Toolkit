"""
OCMS_Toolkit - Oxford Centre for Microbiome Studies Toolkit
============================================================

A collection of bioinformatics pipelines for microbiome studies.

Available pipelines:
- fastqc: Quality control using FastQC and MultiQC
- sra: Download data from SRA/ENA repositories  
- subsample: Subsample FASTQ files

Usage:
    ocms_toolkit <pipeline> <command> [options]

For more information:
    https://github.com/OxfordCMS/OCMS_Toolkit
"""

__version__ = "1.0.1"
__author__ = "Sandi Yen, Nicholas Ilott, Jethro Johnson"
__license__ = "MIT"

# Import main entry point
from ocmstoolkit.ocms_toolkit import main

__all__ = ["main", "__version__"]
