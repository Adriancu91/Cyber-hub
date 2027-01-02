#!/bin/sh
# Trecerea 91 (e25-revizie-os): proba RO91-1 pe procesor, in afara nucleului. Folosire: sh ruleaza.sh
cd "$(dirname "$0")" && cargo run -q --release 2>&1
