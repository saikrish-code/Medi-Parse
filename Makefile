PY ?= python

.PHONY: data train eval test serve

data:
	$(PY) -m medi_parse data

train:
	$(PY) -m medi_parse train

eval:
	$(PY) -m medi_parse eval
	$(PY) -m medi_parse errors

test:
	ruff check .
	$(PY) -m pytest

serve:
	$(PY) -m medi_parse serve
