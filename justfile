default:
    @just --list

doctor:
    @for tool in uv python verilator yosys verible-verilog-lint dot gh; do command -v "$tool" || exit 1; done

setup: doctor
    uv sync --locked

fmt:
    uv run --locked ruff format verification .codex

lint:
    verilator --lint-only -Wall rtl/*.sv
    verilator --lint-only -Wall rtl/control/*.sv
    verible-verilog-lint rtl/control/*.sv
    verible-verilog-lint rtl/*.sv
    uv run --locked ruff format --check verification .codex
    uv run --locked ruff check verification .codex

test:
    uv run --locked pytest -q

coverage:
    uv run --locked pytest --cov=verification --cov-branch

check: lint test architecture

ci: setup check coverage integration synth

integration:
    uv run --locked python verification/simulate.py

architecture:
    mkdir -p build
    yosys -q -p 'read_verilog -sv rtl/*.sv rtl/control/*.sv; hierarchy -check; proc; write_json build/hierarchy.json'
    python3 verification/hierarchy.py

synth: architecture
    yosys -q -l build/generic.log -p 'read_verilog -sv rtl/*.sv; synth -top profiler; stat'
    yosys -q -l build/ecp5.log -p 'read_verilog -sv rtl/*.sv; synth_ecp5 -top profiler -json build/ecp5.json; stat'

review url:
    just --justfile ../optical-hil/justfile review {{quote(url)}}
