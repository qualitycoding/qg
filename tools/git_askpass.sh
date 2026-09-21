#!/bin/sh
# GIT_ASKPASS helper (D-024): answers git's username/password prompts from the environment; never echoes into logs.
case "$1" in
  *sername*) echo "x-access-token" ;;
  *) printf '%s\n' "$GITHUB_TOKEN_QG" ;;
esac
