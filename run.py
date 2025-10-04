#!/usr/bin/env python3
"""
Main entry point for the RAVEN evaluation system.
Supports running evaluations, annotations, and result analysis via command line arguments.
"""

import argparse
from evaluation import annotate, run


def main():
    parser = argparse.ArgumentParser(
        description="RAVEN Evaluation System - Run evaluations, annotations, and analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py eval raven              # Run RAVEN evaluation
  python run.py eval baseline           # Run baseline evaluation
  python run.py annotate raven          # Annotate RAVEN results
  python run.py annotate baseline       # Annotate baseline results
  python run.py results                 # Show analysis results
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Evaluation command
    eval_parser = subparsers.add_parser('eval', help='Run evaluation')
    eval_parser.add_argument(
        'system', 
        choices=['raven', 'baseline'], 
        help='System to evaluate (raven or baseline)'
    )
    
    # Annotation command
    annotate_parser = subparsers.add_parser('annotate', help='Annotate results')
    annotate_parser.add_argument(
        'system', 
        choices=['raven', 'baseline'], 
        help='System results to annotate (raven or baseline)'
    )
    
    # Results command
    results_parser = subparsers.add_parser('results', help='Show analysis results')
    
    args = parser.parse_args()
    
    if args.command == 'eval':
        print(f"Running {args.system} evaluation...")
        run.run(args.system)
    elif args.command == 'annotate':
        print(f"Starting annotation for {args.system} results...")
        annotate.annotate(args.system)
    elif args.command == 'results':
        print("Analyzing results...")
        run.results()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
