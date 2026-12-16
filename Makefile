.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara261 demo

grafico:
	./bin/ara261 grafico assets/grafico.svg

serve:
	./bin/ara261 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara261 grafico /tmp/grafico-261.svg
	diff assets/grafico.svg /tmp/grafico-261.svg
	./bin/ara261 demo > /dev/null
	./bin/ara261 montar exemplo/montagem-exemplo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
