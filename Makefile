create_project:
	echo '{"project_name": "$(PROJECT_NAME)"}' > $(PWD)/skeleton/cookiecutter.json
	cookiecutter $(PWD)/skeleton \
		project_name=$(PROJECT_NAME) \
		--no-input

delete_project:
	@if [ -z "$(PROJECT_NAME)" ]; then \
		echo "PROJECT_NAME required"; \
		exit 1; \
	fi
	rm -rf $(PWD)/$(PROJECT_NAME)

run_project:
	python3 deploy.py $(PROJECT_NAME)