.PHONY: day run test check-day

# Create days/dayN.py from template.py and an empty inputs/inputN.txt.
# Existing files are never overwritten.
day: check-day
	@mkdir -p days inputs
	@if [ -e days/day$(DAY).py ]; then \
		echo "days/day$(DAY).py already exists, skipping"; \
	else \
		sed 's/__DAY__/$(DAY)/g' template.py > days/day$(DAY).py; \
		echo "created days/day$(DAY).py"; \
	fi
	@if [ -e inputs/input$(DAY).txt ]; then \
		echo "inputs/input$(DAY).txt already exists, skipping"; \
	else \
		touch inputs/input$(DAY).txt; \
		echo "created inputs/input$(DAY).txt"; \
	fi

run: check-day
	uv run days/day$(DAY).py

test: check-day
	uv run pytest days/day$(DAY).py -s

check-day:
	@if [ -z "$(DAY)" ]; then echo "usage: make <day|run|test> DAY=3"; exit 1; fi
