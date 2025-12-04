define set-default-container
	ifndef c
	c = sender
	else ifeq (${c},all)
	override c=
	endif
endef

set-container:
	$(eval $(call set-default-container))

build:
	docker compose -f docker-compose.yml build
up:
	docker compose -f docker-compose.yml up -d
down:
	docker compose -f docker-compose.yml down
restart: set-container
	docker compose -f docker-compose.yml restart
shell: set-container
	docker compose -f docker-compose.yml exec $(c) /bin/bash -c 'python manage.py shell'
pre-commit: set-container
	docker compose -f docker-compose.yml run --rm --no-deps $(c) bash -c 'PRE_COMMIT_HOME=.precomcache pre-commit run --all-files'