install:
	uv sync

brain-games:
	uv run brain-games

barin-even:
	uv run brain-even

build:
	uv build

#название файла hexlet_code-0.1.0-py3-none-any
package-install:
	uv tool install dist/*.whl

package-reinstall:
	uv tool install --force dist/*.whl

lint:
    uv run ruff check brain_games

brain-calc:
	uv run brain-calc
