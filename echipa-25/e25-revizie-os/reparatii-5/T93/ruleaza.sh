#!/bin/sh
# Trecerea 93 (e25-revizie-os): taieri in mijlocul lui heal (P6-765), pe procesor, in afara nucleului. Folosire: sh ruleaza.sh
cd "$(dirname "$0")" && cargo run -q --release 2>&1
