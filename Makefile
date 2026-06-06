.PHONY: install-data
install-data:
	@echo "Installing data..."
	chmod +x scripts/download_dataset.sh
	./scripts/download_dataset.sh