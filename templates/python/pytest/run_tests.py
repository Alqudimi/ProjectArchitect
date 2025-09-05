#!/usr/bin/env python3
"""
Test runner with advanced options for {{ project_name }}
Created by {{ generator }} at {{ timestamp }}
"""

import argparse
import sys
import subprocess
import logging
from pathlib import Path

def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="Advanced test runner for {{ project_name }}")
    
    parser.add_argument(
        'test_path',
        nargs='?',
        default='tests/',
        help="Path to test file or directory"
    )
    parser.add_argument(
        '--coverage',
        action='store_true',
        help="Run tests with coverage reporting"
    )
    parser.add_argument(
        '--unit',
        action='store_true',
        help="Run only unit tests"
    )
    parser.add_argument(
        '--integration',
        action='store_true',
        help="Run only integration tests"
    )
    parser.add_argument(
        '--e2e',
        action='store_true',
        help="Run only end-to-end tests"
    )
    parser.add_argument(
        '--parallel',
        type=int,
        help="Number of parallel workers"
    )
    parser.add_argument(
        '--markers',
        type=str,
        help="Run tests with specific markers"
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help="Verbose output"
    )
    parser.add_argument(
        '--quiet',
        action='store_true',
        help="Quiet output"
    )
    parser.add_argument(
        '--html-report',
        action='store_true',
        help="Generate HTML test report"
    )
    parser.add_argument(
        '--junit-xml',
        type=str,
        help="Generate JUnit XML report"
    )
    
    return parser.parse_args()

def build_pytest_command(args):
    """Build pytest command from arguments"""
    
    cmd = ['python', '-m', 'pytest']
    
    # Test path
    if args.unit:
        cmd.append('tests/unit/')
    elif args.integration:
        cmd.append('tests/integration/')
    elif args.e2e:
        cmd.append('tests/e2e/')
    else:
        cmd.append(args.test_path)
    
    # Verbosity
    if args.verbose:
        cmd.append('-v')
    elif args.quiet:
        cmd.append('-q')
    else:
        cmd.append('-v')  # Default to verbose
    
    # Coverage
    if args.coverage:
        cmd.extend([
            '--cov=src',
            '--cov-report=html:htmlcov',
            '--cov-report=term-missing',
            '--cov-report=xml'
        ])
    
    # Parallel execution
    if args.parallel:
        cmd.extend(['-n', str(args.parallel)])
    
    # Markers
    if args.markers:
        cmd.extend(['-m', args.markers])
    
    # Reports
    if args.html_report:
        cmd.extend(['--html=reports/test_report.html', '--self-contained-html'])
    
    if args.junit_xml:
        cmd.extend(['--junit-xml', args.junit_xml])
    
    # Additional options
    cmd.extend([
        '--tb=short',
        '--color=yes',
        '--durations=10'
    ])
    
    return cmd

def main():
    """Main test runner function"""
    
    args = parse_args()
    
    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(__name__)
    
    try:
        # Build pytest command
        cmd = build_pytest_command(args)
        
        logger.info("🧪 Starting {{ project_name }} Test Suite")
        logger.info(f"🚀 Command: {' '.join(cmd)}")
        
        # Create reports directory if needed
        reports_dir = Path('reports')
        reports_dir.mkdir(exist_ok=True)
        
        # Run tests
        result = subprocess.run(cmd, capture_output=False)
        
        # Log results
        if result.returncode == 0:
            logger.info("✅ All tests passed!")
        else:
            logger.error(f"❌ Some tests failed (exit code: {result.returncode})")
        
        # Coverage report location
        if args.coverage:
            logger.info("📊 Coverage report generated: htmlcov/index.html")
        
        # HTML report location
        if args.html_report:
            logger.info("📋 HTML test report: reports/test_report.html")
        
        return result.returncode
        
    except FileNotFoundError:
        logger.error("❌ pytest not found. Please install pytest: pip install pytest")
        return 1
    except Exception as e:
        logger.error(f"❌ Test execution error: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())