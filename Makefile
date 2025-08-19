# SPX Prediction Interview Project - Makefile
# Common commands for project management

.PHONY: help install test run examples clean setup

# Default target
help:
	@echo "SPX Prediction Interview Project - Available Commands"
	@echo "=================================================="
	@echo ""
	@echo "Setup Commands:"
	@echo "  setup      - Install dependencies and setup project"
	@echo "  install    - Install project dependencies"
	@echo ""
	@echo "Testing Commands:"
	@echo "  test       - Run all tests to verify setup"
	@echo "  examples   - Run example usage scripts"
	@echo ""
	@echo "Execution Commands:"
	@echo "  run        - Run the main project"
	@echo "  run-small  - Run with smaller dataset for testing"
	@echo ""
	@echo "Utility Commands:"
	@echo "  clean      - Clean generated files and cache"
	@echo "  format     - Format code with black"
	@echo "  lint       - Run linting checks"
	@echo "  docs       - Generate documentation"
	@echo ""

# Setup commands
setup: install
	@echo "✅ Project setup complete!"

install:
	@echo "📥 Installing dependencies..."
	pip install -r requirements.txt
	@echo "✅ Dependencies installed!"

# Testing commands
test:
	@echo "🧪 Running setup tests..."
	python test_setup.py

examples:
	@echo "📚 Running examples..."
	python example_usage.py

# Execution commands
run:
	@echo "🚀 Running main project..."
	python main.py

run-small:
	@echo "🧪 Running with small dataset..."
	@echo "Modify main.py to use smaller data for testing"

# Utility commands
clean:
	@echo "🧹 Cleaning project..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "*.log" -delete
	@echo "✅ Project cleaned!"

format:
	@echo "🎨 Formatting code..."
	black *.py
	@echo "✅ Code formatted!"

lint:
	@echo "🔍 Running linting checks..."
	flake8 *.py
	@echo "✅ Linting complete!"

docs:
	@echo "📚 Generating documentation..."
	@echo "Documentation generation not yet implemented"
	@echo "See README.md for current documentation"

# Development commands
dev-install:
	@echo "🔧 Installing development dependencies..."
	pip install -e .
	pip install -r requirements.txt
	@echo "✅ Development setup complete!"

# Quick validation
validate:
	@echo "🔍 Validating project structure..."
	@test -f main.py || (echo "❌ main.py not found" && exit 1)
	@test -f requirements.txt || (echo "❌ requirements.txt not found" && exit 1)
	@test -f README.md || (echo "❌ README.md not found" && exit 1)
	@test -f data.csv || (echo "❌ data.csv not found" && exit 1)
	@echo "✅ Project structure validated!"

# Show project info
info:
	@echo "📊 Project Information"
	@echo "====================="
	@echo "Project: SPX Prediction Interview"
	@echo "Python version: $(shell python --version 2>/dev/null || echo 'Not available')"
	@echo "Pip version: $(shell pip --version 2>/dev/null || echo 'Not available')"
	@echo "Data file size: $(shell ls -lh data.csv 2>/dev/null | awk '{print $$5}' || echo 'Not available')"
	@echo "Project files: $(shell ls -1 *.py *.md *.txt *.csv 2>/dev/null | wc -l | tr -d ' ') files"
