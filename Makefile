.PHONY: resume status next trace impact doctor workflow validate strict sync check test verify

resume:
	python3 scripts/sdd.py resume

status:
	python3 scripts/sdd.py status

next:
	python3 scripts/sdd.py next

trace:
	python3 scripts/sdd.py trace

impact:
	python3 scripts/sdd.py impact

workflow:
	python3 scripts/sdd.py workflow

doctor:
	python3 scripts/sdd.py doctor

validate:
	python3 scripts/sdd.py validate

strict:
	python3 scripts/sdd.py validate --strict

sync:
	python3 scripts/sdd.py sync

check:
	python3 scripts/sdd.py validate && python3 scripts/sdd.py sync --check

test:
	python3 -m unittest discover -s tests -q

verify: sync check test
