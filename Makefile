.PHONY: paper check
paper:
	mkdir -p tmp/pdfs output/pdf
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs gaps.tex
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs gaps.tex
	cp tmp/pdfs/gaps.pdf output/pdf/gaps.pdf
check:
	mkdir -p tmp
	python3 check.py > tmp/results.txt
	diff -u checks.txt tmp/results.txt

.PHONY: energy
energy:
	mkdir -p tmp/pdfs output/pdf
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs energy.tex
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs energy.tex
	cp tmp/pdfs/energy.pdf output/pdf/energy.pdf

.PHONY: check-energy
check-energy:
	mkdir -p tmp
	python3 energy_check.py > tmp/energy-results.txt
	diff -u energy_checks.txt tmp/energy-results.txt

.PHONY: check-classification check-sections check-all
check-classification:
	mkdir -p tmp
	python3 classify.py > tmp/classification.txt
	diff -u classification.txt tmp/classification.txt

SECTION_FLAGS = -std=c++17 -O3 -Wall -Wextra
ifeq ($(shell uname -s),Darwin)
SECTION_FLAGS += -isystem $(shell xcrun --show-sdk-path)/usr/include/c++/v1
endif
tmp/sections: sections.cpp
	mkdir -p tmp
	$(CXX) $(SECTION_FLAGS) $< -o $@
check-sections: tmp/sections
	tmp/sections > tmp/sections.txt
	diff -u sections.txt tmp/sections.txt
check-all: check check-energy check-classification check-sections

.PHONY: notes
notes:
	mkdir -p tmp/pdfs output/pdf
	python3 notes_pdf.py > tmp/pdfs/notes.tex
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs tmp/pdfs/notes.tex
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs tmp/pdfs/notes.tex
	cp tmp/pdfs/notes.pdf output/pdf/notes.pdf
