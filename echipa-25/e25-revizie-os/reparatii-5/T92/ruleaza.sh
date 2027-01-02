#!/bin/sh
# Trecerea 92 (e25-revizie-os): proba RO92-1 pe procesor, in afara nucleului. Folosire: sh ruleaza.sh
cd "$(dirname "$0")" && cargo run -q --release 2>&1
