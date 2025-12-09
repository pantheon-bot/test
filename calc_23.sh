#!/usr/bin/env bash
# Simple script to print the result of 23 multiplied by 23.
set -euo pipefail

result=$((23 * 23))
echo "23 * 23 = ${result}"
