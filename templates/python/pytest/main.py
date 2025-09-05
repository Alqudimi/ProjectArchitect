#!/usr/bin/env python3
"""
{{ project_name }} - Testing Framework
Created by {{ generator }} at {{ timestamp }}

Main entry point for running tests and test management.
"""

import os
import sys
import logging
import pytest
from pathlib import Path

# Add src to Python path
sys.path.append(str(Path(__file__).parent / "src"))

from src.utils.logger import setup_logging

def main():
    """Main testing function"""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("🧪 Starting {{ project_name }} Test Suite")
        
        # Default test configuration
        test_args = [
            'tests/',
            '-v',
            '--tb=short',
            '--color=yes',
            '--durations=10'
        ]
        
        # Add coverage if requested
        if '--coverage' in sys.argv:
            test_args.extend([
                '--cov=src',
                '--cov-report=html',
                '--cov-report=term-missing'
            ])
        
        # Add specific test file if provided
        if len(sys.argv) > 1 and not sys.argv[1].startswith('--'):
            test_file = sys.argv[1]
            test_args = [test_file] + test_args[1:]
        
        logger.info(f"🚀 Running tests with args: {' '.join(test_args)}")
        
        # Run pytest
        exit_code = pytest.main(test_args)
        
        if exit_code == 0:
            logger.info("✅ All tests passed!")
        else:
            logger.error(f"❌ Some tests failed (exit code: {exit_code})")
        
        return exit_code
        
    except Exception as e:
        logger.error(f"❌ Test execution error: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())