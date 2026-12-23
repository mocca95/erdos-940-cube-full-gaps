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
